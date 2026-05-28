<div align="center">

# 📚 LLM Wiki

### Turn a folder of PDFs into a cross-linked, queryable knowledge base — with **zero external API keys**.

*Built for [Visual Studio Code](https://code.visualstudio.com) + GitHub Copilot agent mode using the [Model Context Protocol](https://modelcontextprotocol.io).*

![Python](https://img.shields.io/badge/python-3.11+-blue?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688?logo=fastapi&logoColor=white)
![MCP](https://img.shields.io/badge/MCP-1.2+-8A2BE2)
![VSCode](https://img.shields.io/badge/VS%20Code-Copilot%20Agent-007ACC?logo=visualstudiocode&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-green)

</div>

---

## ✨ What this is

LLM Wiki is a **PDF → Wiki → Q&A pipeline** where your IDE's own LLM does the heavy lifting through the [Model Context Protocol](https://modelcontextprotocol.io). You drop PDFs into a folder, ask Copilot in agent mode to *"build the wiki,"* and it produces a set of cross-linked markdown pages that you can then query in natural language — strictly grounded in what's saved on disk.

> ✅ **No OpenAI / Anthropic / OpenRouter keys**
> ✅ **No vectors, no embeddings, no databases**
> ✅ **Fully offline-capable rendering**
> ✅ **Auditable** — every "fact" maps to a markdown file you can open

---

## 🤔 Why not just use RAG?

**Retrieval-Augmented Generation (RAG)** chunks documents, embeds them as vectors, stashes them in a vector DB, and at query time retrieves the top-K chunks to stuff into the prompt. It's powerful — and overkill for a lot of cases.

| Concern | Classic RAG | LLM Wiki |
|---|---|---|
| **Storage** | Chunked vectors in a DB (Chroma, Pinecone, …) | Plain `.md` files on disk |
| **Embedding model** | Required (OpenAI, BGE, etc.) | None |
| **External API key** | Usually required | **None** |
| **Inspectability** | Vectors are opaque | Open any page in any text editor |
| **Cross-references** | Implicit through similarity | **Explicit** markdown links between pages |
| **Update cost** | Re-chunk + re-embed | Edit the markdown file |
| **Cost per query** | Embedding + completion | Just the LLM call your IDE already pays for |
| **"Why did it answer that?"** | Trace top-K chunks | Trace cited filenames |
| **Best for** | Millions of docs, semantic similarity | Curated knowledge bases, study guides, runbooks |

In short: **RAG is a search index. LLM Wiki is a hand-curated knowledge graph the LLM helped you build.**

When the wiki is small-to-medium (under a few hundred pages) and you care about quality over scale, this approach gives you a result that's easier to read, easier to edit, and easier to trust.

---

## 🏗️ Architecture

```
┌─────────────────────────┐         ┌──────────────────────────┐
│   source_pdfs/          │         │  VS Code + Copilot       │
│   ── 01_topic_a.pdf     │         │  (Agent mode)            │
│   ── 02_topic_b.pdf     │ <─read─ │                          │
│   ── ...                │         │  reasons + writes        │
└─────────────────────────┘         │  cross-references        │
                                    └────────────┬─────────────┘
                                                 │
                                       MCP tools (stdio)
                                                 │
                                    ┌────────────▼─────────────┐
                                    │   mcp_server.py          │
                                    │   ── list/read PDFs      │
                                    │   ── save/read pages     │
                                    │   ── search wiki         │
                                    └────────────┬─────────────┘
                                                 │
┌─────────────────────────┐                      │
│   http://localhost:8080 │ <──renders── wiki/ ──┘
│   (FastAPI viewer)      │             ── *.md
└─────────────────────────┘
```

Three loosely-coupled pieces:

1. **`mcp_server.py`** — A FastMCP server that exposes 8 tools to Copilot (PDF reading, wiki CRUD, search). PDFs get a "Related Topics" sanitization step on the way out so the LLM has to infer cross-references from real content, not from copy-pasted hints.
2. **`wiki/`** — Plain markdown. The single source of truth. Editable by hand. Cross-linked with `[Page](Page.md)`-style links.
3. **`app.py`** — A read-only FastAPI viewer. Renders pages with `python-markdown` (server-side, no JS). Bound to loopback by default.

---

## 📦 Project layout

```
llm_wiki/
├── source_pdfs/          # 📥 DROP YOUR PDFS HERE
│   └── *.pdf
│
├── wiki/                 # 📝 LLM-generated markdown (gitignore if private)
│   └── *.md
│
├── templates/            # FastAPI/Jinja2 templates for the viewer
│   ├── index.html        # wiki index
│   └── page.html         # rendered page view
│
├── mcp_server.py         # 🔌 MCP server (Copilot talks to this)
├── app.py                # 🖥️  read-only HTTP viewer
├── requirements.txt
├── .env.example          # copy to .env (no API keys needed)
├── mcp.example.json      # snippet for .vscode/mcp.json
└── README.md
```

---

## 🧩 Dependencies — what & why

| Package | Why it's here |
|---|---|
| **`mcp`** | The Model Context Protocol SDK. `FastMCP` lets us expose Python functions as tools the IDE LLM can call. |
| **`pymupdf`** (fitz) | Fast, pure-Python PDF text extraction. Better layout fidelity than alternatives like PyPDF2. |
| **`fastapi`** | Minimal HTTP framework for the viewer. Auto-generated OpenAPI docs at `/docs`. |
| **`uvicorn[standard]`** | ASGI server with `httptools` + `watchfiles` for fast local dev. |
| **`jinja2`** | Server-side templating for the viewer. |
| **`markdown`** | Server-side markdown → HTML. Replaces a CDN-loaded JS library so the viewer runs fully offline. |

---

## 🚀 Quick start

### Prerequisites
- Python **3.11+**
- [Visual Studio Code](https://code.visualstudio.com) **1.99+** (April 2025 or later) with the **GitHub Copilot** + **GitHub Copilot Chat** extensions
- An active GitHub Copilot subscription (Free, Pro, or Business — agent mode is supported across tiers)

### 1️⃣  Clone & install

```bash
git clone https://github.com/<you>/llm_wiki.git
cd llm_wiki

python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux

pip install -r requirements.txt
```

### 2️⃣  Drop your PDFs

```
llm_wiki/
└── source_pdfs/
    ├── 01_intro.pdf
    ├── 02_architecture.pdf
    └── ...
```

The MCP server reads from this folder. PDFs only — other formats are rejected.

### 3️⃣  Register the MCP server with VS Code

Create **`.vscode/mcp.json`** in your workspace:

```jsonc
{
  "servers": {
    "llm-wiki": {
      "type": "stdio",
      "command": "C:\\absolute\\path\\to\\llm_wiki\\.venv\\Scripts\\python.exe",
      "args": [
        "C:\\absolute\\path\\to\\llm_wiki\\mcp_server.py"
      ]
    }
  }
}
```

> 💡 A copy of this snippet lives in `mcp.example.json`. macOS / Linux users: replace the Windows paths with `./.venv/bin/python` and `./mcp_server.py` (or absolute equivalents).
>
> 💡 Prefer a global config? Put the same `servers` block under the `"mcp"` key in your VS Code user **settings.json** instead.

**Activate the server:**

1. Open the Command Palette (`Ctrl+Shift+P`) and run **`MCP: List Servers`** → start `llm-wiki`.
2. Open the Copilot Chat panel (`Ctrl+Alt+I`).
3. Switch the chat mode dropdown to **Agent**.
4. Click the 🔧 *tools* icon in the chat input — you should see the 8 `llm-wiki` tools listed. Enable them.

### 4️⃣  Build the wiki

In the Copilot Chat input (still in Agent mode), ask:

> *"Build the wiki from all source PDFs."*

Copilot will:
1. Call `list_source_pdfs` to see what's available.
2. For each PDF, call `read_source_pdf` (with the "Related Topics" hints already stripped server-side).
3. Generate one wiki page per source plus extra concept pages where topics span multiple documents.
4. Call `save_wiki_page` for each. VS Code prompts for confirmation on the first invocation of each tool — click **Allow** (or **Allow in this session / workspace** for less friction).

The pages land in `wiki/` as `.md` files. Open any in your editor or refresh the viewer.

### 5️⃣  Start the viewer (optional)

```bash
python app.py
```

Then open **http://127.0.0.1:8080** to browse:

- 📑 Index of all pages on the home route
- 📖 Server-rendered markdown at `/view/<filename>`
- 📝 Raw markdown at `/wiki/<filename>`

The viewer is **read-only**. Bind to a different host/port via `HOST` and `PORT` env vars in `.env`.

### 6️⃣  Ask questions

Back in Copilot Chat (Agent mode), ask anything that's covered by the source material:

> *"What detection methods exist for Kerberoasting?"*
>
> *"Walk me through how an attacker escalates from a single workstation to a Golden Ticket. Cite the relevant pages."*

Copilot will use `search_wiki` and `read_wiki_page` to find the answer **strictly from `wiki/`**, and cite the filenames it used.

If a question isn't covered by the wiki, you'll get a clean *"not in wiki memory"* response rather than a hallucination.

---

## 🛠️ MCP tools reference

| Tool | Type | Purpose |
|---|---|---|
| `list_source_pdfs` | read | List PDFs in `source_pdfs/` |
| `read_source_pdf` | read | Read a PDF (with Related Topics hints stripped) |
| `list_wiki_pages` | read | List markdown pages in `wiki/` |
| `read_wiki_page` | read | Read one page |
| `search_wiki` | read | Substring search across all pages |
| `save_wiki_page` | **write** | Create / overwrite a page (writes to disk) |
| `delete_wiki_page` | **write** | Delete a single page |
| `reset_wiki` | **write** | Wipe `wiki/` for a clean rebuild |

VS Code prompts for confirmation on each tool the first time it's invoked. You can grant per-call, per-session, or per-workspace approval from the prompt. Write tools are flagged so you stay in control of disk modifications.

All file paths are sanitized to prevent traversal outside `source_pdfs/` and `wiki/`.

---

## 🔄 Common workflows

**Update a single PDF** → drop the new version in `source_pdfs/`, ask Copilot to regenerate just that page.

**Rebuild from scratch** → ask Copilot to call `reset_wiki` then `"build the wiki from all source PDFs"`.

**Hand-edit a page** → just open `wiki/<page>.md` in your editor. The next question will see your edits.

**Browse without VS Code** → run `python app.py` and use the viewer at `localhost:8080`.

**Restart the MCP server after editing `mcp_server.py`** → Command Palette → `MCP: List Servers` → restart `llm-wiki`.

---

## 🔒 Security notes

- The viewer binds to **127.0.0.1** by default. To expose it on the LAN, set `HOST=0.0.0.0` in `.env` (and add auth in front of it if the wiki has anything sensitive).
- The MCP server's path-handling rejects anything that resolves outside `source_pdfs/` or `wiki/`.
- No external network calls are made by the app or MCP server.
- The `.gitignore` excludes `.env`, `.venv/`, and `__pycache__/`. Don't commit secrets.

---

## ❓ FAQ

**Does this work outside VS Code?** Yes. The MCP server speaks standard MCP over stdio, so it works with any MCP-aware client (Claude Desktop, Cursor, Continue, etc.). Adapt the config to that client's format — most use `mcpServers` instead of VS Code's `servers`.

**Can I use other file formats?** Today: PDFs. To add `.docx`, `.html`, `.txt`, extend `_extract_pdf_text` in `mcp_server.py` (it's a few lines).

**What about images / figures?** PyMuPDF gives you images too — they're just not surfaced through the current MCP tools. Pull request territory.

**Is this RAG?** No. RAG retrieves vector-similar chunks at query time. Here, the LLM has read every page during build and uses tool-driven lookups to ground its answers. No embeddings, no vector DB.

**My tools don't show up in Copilot Chat.** Make sure (1) the chat is in **Agent** mode (dropdown next to the chat input), (2) the server is started (`MCP: List Servers`), and (3) you've enabled the tools from the 🔧 icon in the chat input.

---

<div align="center">

Built with 🧠 + 🔌 — the LLM does the thinking, MCP does the plumbing.

</div>
