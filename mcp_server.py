"""
LLM Wiki MCP Server

Exposes the cybersecurity-wiki workflow as MCP tools so Kiro (the host LLM)
can ingest source PDFs, build a markdown wiki, and answer questions
strictly from that wiki. No external LLM API key is required.

Tools:
    list_source_pdfs
    read_source_pdf
    list_wiki_pages
    read_wiki_page
    save_wiki_page
    delete_wiki_page
    search_wiki
    reset_wiki
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import List

import fitz  # PyMuPDF
from mcp.server.fastmcp import FastMCP

# =========================================================
# PATHS
# =========================================================

BASE_DIR = Path(__file__).parent.resolve()
SOURCE_DIR = BASE_DIR / "source_pdfs"
WIKI_DIR = BASE_DIR / "wiki"

SOURCE_DIR.mkdir(exist_ok=True)
WIKI_DIR.mkdir(exist_ok=True)

# =========================================================
# PDF CLEANING
# =========================================================

# In the source PDFs every doc ends with a "Related Topics: - See X.pdf"
# cross-reference block. We strip it so the wiki author has to infer
# relationships from real content, not from those hard-coded hints.
RELATED_TOPICS_PATTERN = re.compile(
    r"\n?\s*Related\s*Topics?\s*:.*\Z",
    re.IGNORECASE | re.DOTALL,
)

# Drop any orphan "<filename>.pdf - See ..." lines that sometimes leak
# out of the cross-reference block when it wraps oddly.
PDF_REFERENCE_LINE = re.compile(
    r"^\s*-?\s*(?:See\s+)?[\w\-]+\.pdf\b.*$",
    re.IGNORECASE | re.MULTILINE,
)


def _clean_text(text: str) -> str:
    text = RELATED_TOPICS_PATTERN.sub("", text)
    text = PDF_REFERENCE_LINE.sub("", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def _extract_pdf_text(pdf_path: Path) -> str:
    doc = fitz.open(pdf_path)
    try:
        raw = "".join(page.get_text() for page in doc)
    finally:
        doc.close()
    return _clean_text(raw)


# =========================================================
# FILENAME SAFETY
# =========================================================

def _safe_pdf_name(name: str) -> Path:
    """Resolve a PDF filename inside SOURCE_DIR, preventing traversal."""
    candidate = (SOURCE_DIR / name).resolve()
    if SOURCE_DIR not in candidate.parents and candidate != SOURCE_DIR:
        raise ValueError("Path escapes source_pdfs/")
    if candidate.suffix.lower() != ".pdf":
        raise ValueError("Only .pdf files are accepted")
    return candidate


def _safe_wiki_name(name: str) -> Path:
    """Sanitize a wiki page name and resolve it inside WIKI_DIR."""
    stem = Path(name).stem  # drop any extension
    cleaned = re.sub(r"[^A-Za-z0-9_\-]+", "_", stem).strip("_") or "Untitled"
    candidate = (WIKI_DIR / f"{cleaned}.md").resolve()
    if WIKI_DIR not in candidate.parents:
        raise ValueError("Path escapes wiki/")
    return candidate


# =========================================================
# MCP SERVER
# =========================================================

mcp = FastMCP("llm-wiki")


@mcp.tool()
def list_source_pdfs() -> List[str]:
    """List the PDF filenames available in source_pdfs/."""
    return sorted(p.name for p in SOURCE_DIR.glob("*.pdf"))


@mcp.tool()
def read_source_pdf(filename: str) -> str:
    """Return cleaned text from a PDF in source_pdfs/.

    The 'Related Topics' cross-reference block is stripped so the model
    cannot lean on those hints when building the wiki.
    """
    path = _safe_pdf_name(filename)
    if not path.exists():
        raise FileNotFoundError(f"{filename} not found in source_pdfs/")
    text = _extract_pdf_text(path)
    if not text:
        raise ValueError(f"No extractable text in {filename}")
    return text


@mcp.tool()
def list_wiki_pages() -> List[str]:
    """List the wiki page filenames currently saved in wiki/."""
    return sorted(p.name for p in WIKI_DIR.glob("*.md"))


@mcp.tool()
def read_wiki_page(name: str) -> str:
    """Read the markdown body of a wiki page by filename or stem."""
    path = _safe_wiki_name(name)
    if not path.exists():
        raise FileNotFoundError(f"Wiki page '{name}' not found")
    return path.read_text(encoding="utf-8")


@mcp.tool()
def save_wiki_page(name: str, content: str, source_pdf: str = "") -> str:
    """Save (or overwrite) a markdown wiki page.

    Args:
        name: Page name. Extension and unsafe characters are normalised.
        content: Markdown body.
        source_pdf: Optional originating PDF, recorded as a comment header.

    Returns the relative path that was written.
    """
    path = _safe_wiki_name(name)
    header = ""
    if source_pdf:
        header = f"<!-- generated from: {source_pdf} -->\n\n"
    path.write_text(header + content.strip() + "\n", encoding="utf-8")
    return str(path.relative_to(BASE_DIR).as_posix())


@mcp.tool()
def delete_wiki_page(name: str) -> str:
    """Delete a single wiki page."""
    path = _safe_wiki_name(name)
    if not path.exists():
        raise FileNotFoundError(f"Wiki page '{name}' not found")
    path.unlink()
    return f"Deleted {path.name}"


@mcp.tool()
def search_wiki(query: str, max_results: int = 10) -> List[dict]:
    """Case-insensitive substring search across every wiki page.

    Returns a list of {file, line_no, line} matches.
    """
    if not query.strip():
        return []
    needle = query.lower()
    hits: List[dict] = []
    for page in sorted(WIKI_DIR.glob("*.md")):
        for i, line in enumerate(page.read_text(encoding="utf-8").splitlines(), 1):
            if needle in line.lower():
                hits.append({"file": page.name, "line_no": i, "line": line.strip()})
                if len(hits) >= max_results:
                    return hits
    return hits


@mcp.tool()
def reset_wiki() -> str:
    """Delete every page in wiki/. Useful before a clean rebuild."""
    removed = 0
    for page in WIKI_DIR.glob("*.md"):
        page.unlink()
        removed += 1
    return f"Removed {removed} wiki page(s)."


# =========================================================
# ENTRYPOINT
# =========================================================

if __name__ == "__main__":
    # FastMCP defaults to stdio transport, which is what Kiro uses.
    mcp.run()
