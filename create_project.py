#!/usr/bin/env python3
"""Scaffold the Enterprise HR Policy Agentic RAG Copilot project tree.

Creates the directory layout and stub files documented in README section 6
("Project Structure"). Existing files are left untouched unless --force is
passed, so the script is safe to re-run.

Usage:
    python create_project.py
    python create_project.py --dry-run
    python create_project.py --force
    python create_project.py --root path/to/target
"""

from __future__ import annotations

import argparse
from pathlib import Path

DEFAULT_ROOT = Path(__file__).resolve().parent

# Directories that must exist even though they hold no committed files.
EMPTY_DIRS = ("uploads",)

# Relative path -> stub content. Order is preserved in the report.
FILES: dict[str, str] = {
    # ------------------------------------------------------------------ app
    "app/__init__.py": '"""Enterprise HR Policy Agentic RAG Copilot application package."""\n',
    "app/main.py": '''"""FastAPI application entry point."""
from fastapi import FastAPI

app = FastAPI(title="Enterprise HR Policy & Employee Support Agentic RAG Copilot")

# TODO: mount StaticFiles, register templates, include app.api.routes.router
''',
    "app/api/__init__.py": '"""HTTP API layer."""\n',
    "app/api/routes.py": '''"""REST endpoints for the HR Policy Copilot API."""
from fastapi import APIRouter

router = APIRouter(prefix="/api", tags=["chat"])

# TODO: POST /chat -> invoke the LangGraph workflow and return the answer
# TODO: POST /documents -> authorized HR upload for ingestion
''',
    "app/core/__init__.py": '"""Configuration and logging helpers."""\n',
    "app/core/config.py": '''"""Application settings loaded from the environment."""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # TODO: OPENAI_API_KEY, TAVILY_API_KEY, PINECONE_API_KEY,
    #       PINECONE_INDEX_NAME, PINECONE_NAMESPACE, OPENAI_MODEL,
    #       EMBEDDING_MODEL, ADMIN_API_KEY, APP_ENV
    app_env: str = "development"


settings = Settings()
''',
    "app/core/logging.py": '''"""Centralised logging configuration."""
import logging

# TODO: configure handlers, formatters and log levels
logger = logging.getLogger("hr_copilot")
''',
    "app/rag/__init__.py": '"""Agentic RAG workflow components."""\n',
    "app/rag/state.py": '''"""LangGraph state definition for the agentic RAG workflow."""
from typing import TypedDict

# TODO: question, documents, web_results, route, kb_grade, web_grade,
#       retries, answer, decision_path
class GraphState(TypedDict, total=False):
    question: str
''',
    "app/rag/vectorstore.py": '''"""Pinecone vector store wiring and embeddings."""
# TODO: build the Pinecone index handle, embedding model and retriever
''',
    "app/rag/workflow.py": '''"""LangGraph graph: route -> retrieve -> grade -> (web) -> generate."""
# TODO: define nodes, conditional edges and compile the graph
''',
    "app/services/__init__.py": '"""Application services."""\n',
    "app/services/audit.py": '''"""SQLite audit log of graph decision paths."""
# TODO: create the audit table and record one row per request
''',
    "app/services/ingestion.py": '''"""Document loading, splitting and upsert into Pinecone."""
# TODO: support PDF (pypdf), DOCX (python-docx) and Markdown sources
''',
    # ------------------------------------------------------------ sample KB
    "data/sample_kb/company_hr_handbook.md": """# Company HR Handbook

Placeholder for the private HR knowledge base.

## Annual Leave

TODO: state the annual leave entitlement.

## Remote Work

TODO: state the remote-work policy.
""",
    "data/sample_kb/hr_operations_runbook.md": """# HR Operations Runbook

Placeholder for internal HR operations procedures.

## Onboarding

TODO: describe the onboarding checklist.
""",
    # ------------------------------------------------------------- frontend
    "static/css/style.css": """/* HR Policy Copilot styles */
:root {
  color-scheme: light dark;
}

body {
  font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
  margin: 0;
}
""",
    "static/js/app.js": """// HR Policy Copilot frontend logic
// TODO: POST questions to /api/chat and render the answer plus decision path
""",
    "templates/index.html": """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>HR Policy Copilot</title>
  <link rel="stylesheet" href="/static/css/style.css">
</head>
<body>
  <main id="app">
    <h1>HR Policy Copilot</h1>
    <!-- TODO: chat transcript, input box, decision-path panel -->
  </main>
  <script src="/static/js/app.js"></script>
</body>
</html>
""",
    # -------------------------------------------------------------- scripts
    "run.py": '''"""Development entry point: python run.py."""
import uvicorn

if __name__ == "__main__":
    # TODO: read host/port from settings
    uvicorn.run("app.main:app", host="127.0.0.1", port=8080, reload=True)
''',
    "ingest_sample_kb.py": '''"""Load data/sample_kb into the Pinecone index."""
# TODO: read the sample documents, split them, embed and upsert
''',
    "Dockerfile": """FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8080

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]
""",
}


def build_plan(root: Path) -> list[tuple[Path, str | None]]:
    """Return (path, content) pairs; content is None for plain directories."""
    plan: list[tuple[Path, str | None]] = [(root / d, None) for d in EMPTY_DIRS]
    plan.extend((root / rel, text) for rel, text in FILES.items())
    return plan


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Scaffold the project tree from README section 6.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=DEFAULT_ROOT,
        help="target directory (default: directory containing this script)",
    )
    parser.add_argument("--force", action="store_true", help="overwrite existing files")
    parser.add_argument("--dry-run", action="store_true", help="report without writing")
    args = parser.parse_args(argv)

    root = args.root.expanduser().resolve()
    if not root.exists() and not args.dry_run:
        root.mkdir(parents=True, exist_ok=True)

    created = skipped = 0

    for path, content in build_plan(root):
        rel = path.relative_to(root)

        if content is None:  # directory only
            if not args.dry_run:
                path.mkdir(parents=True, exist_ok=True)
            print(f"[dir]     {rel}")
            continue

        if path.exists() and not args.force:
            print(f"[skip]    {rel}  (exists)")
            skipped += 1
            continue

        action = "would-add" if args.dry_run else "created"
        print(f"[{action:<9}] {rel}")
        created += 1
        if not args.dry_run:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")

    verb = "would create" if args.dry_run else "created"
    print(f"\n{verb} {created} file(s), skipped {skipped} existing file(s) in {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
