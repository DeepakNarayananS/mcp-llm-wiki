"""
LLM Wiki - Read-only viewer for the wiki/ folder.

The wiki itself is built and queried by Kiro through the MCP server
(mcp_server.py). This FastAPI app just renders the saved markdown pages
for human browsing. No external LLM API key required.
"""

import os
import re
from pathlib import Path
from typing import List, Tuple

import markdown
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse, PlainTextResponse
from fastapi.templating import Jinja2Templates

# =========================================================
# DIRECTORIES
# =========================================================

BASE_DIR = Path(__file__).parent
WIKI_DIR = BASE_DIR / "wiki"
TEMPLATES_DIR = BASE_DIR / "templates"

WIKI_DIR.mkdir(exist_ok=True)

# =========================================================
# FASTAPI
# =========================================================

app = FastAPI(title="LLM Wiki Viewer")
templates = Jinja2Templates(directory=str(TEMPLATES_DIR))

# =========================================================
# HELPERS
# =========================================================

def list_wiki_pages() -> List[Tuple[str, str]]:
    """Return (filename, title) for every wiki page on disk."""
    pages: List[Tuple[str, str]] = []
    for file in sorted(WIKI_DIR.iterdir()):
        if file.suffix.lower() != ".md":
            continue
        title = file.stem.replace("_", " ")
        for line in file.read_text(encoding="utf-8").splitlines():
            if line.startswith("# "):
                title = line.lstrip("# ").strip()
                break
        pages.append((file.name, title))
    return pages


def read_page(name: str) -> str:
    safe = re.sub(r"[^A-Za-z0-9_\-\.]", "", name)
    path = WIKI_DIR / safe
    if not path.exists() or path.suffix.lower() != ".md":
        raise HTTPException(status_code=404, detail="Page not found")
    return path.read_text(encoding="utf-8")


# =========================================================
# ROUTES
# =========================================================

NOT_FOUND_RESPONSE = {404: {"description": "Wiki page not found"}}


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    pages = list_wiki_pages()
    return templates.TemplateResponse(
        request,
        "index.html",
        {"pages": pages, "page_count": len(pages)},
    )


@app.get(
    "/wiki/{name}",
    response_class=PlainTextResponse,
    responses=NOT_FOUND_RESPONSE,
)
async def view_page_raw(name: str):
    return read_page(name)


@app.get(
    "/view/{name}",
    response_class=HTMLResponse,
    responses=NOT_FOUND_RESPONSE,
)
async def view_page_rendered(request: Request, name: str):
    content = read_page(name)
    title = name
    for line in content.splitlines():
        if line.startswith("# "):
            title = line.lstrip("# ").strip()
            break
    rendered = markdown.markdown(
        content,
        extensions=["fenced_code", "tables", "sane_lists"],
        output_format="html5",
    )
    return templates.TemplateResponse(
        request,
        "page.html",
        {"title": title, "filename": name, "rendered": rendered},
    )


# =========================================================
# ENTRYPOINT
# =========================================================

if __name__ == "__main__":
    import uvicorn

    # Bind to loopback by default; override with HOST=0.0.0.0 if you ever
    # need to expose the viewer on the LAN.
    host = os.getenv("HOST", "127.0.0.1")
    port = int(os.getenv("PORT", "8080"))
    uvicorn.run(app, host=host, port=port)
