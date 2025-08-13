#!/usr/bin/env python3
"""
ingest.py
---------
Index exported Notion markdown into a local FAISS vector store.

Usage:
  python src/ingest.py
  python src/ingest.py --rebuild
  python src/ingest.py --chunk-size 1200 --chunk-overlap 150 --glob "**/*.md"

Requirements:
  - langchain
  - langchain-community
  - langchain-openai
  - langchain-text-splitters
  - faiss-cpu
  - openai
  - tiktoken
  - python-dotenv

Environment:
  - Set OPENAI_API_KEY in a .env file or your shell.

Folder layout (expected):
  notion-RAG-agent/
    ├─ data/                 # your exported Notion .md files
    ├─ src/
    │   ├─ ingest.py         # this file
    │   └─ app.py            # (the query app you'll add next)
    └─ vectorstore/          # created automatically (FAISS index)
"""

import argparse
import os
from pathlib import Path
from typing import List

from dotenv import load_dotenv

# LangChain core
from langchain.docstore.document import Document
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter

# OpenAI embeddings via LangChain
from langchain_openai import OpenAIEmbeddings


# --------- Configuration defaults ---------
DATA_DIR = Path("data")
VECTOR_DIR = Path("vectorstore")         # Where FAISS index will be saved
INDEX_NAME = "notion_faiss"              # Folder under VECTOR_DIR
DEFAULT_GLOB = "**/*.md"
DEFAULT_CHUNK_SIZE = 1000
DEFAULT_CHUNK_OVERLAP = 120


def find_markdown_files(root: Path, glob_pattern: str) -> List[Path]:
    paths = sorted(root.glob(glob_pattern))
    return [p for p in paths if p.is_file() and p.suffix.lower() == ".md"]


def load_documents(paths: List[Path]) -> List[Document]:
    docs: List[Document] = []
    for p in paths:
        try:
            text = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            # Fallback if some file has odd encoding
            text = p.read_text(errors="ignore")
        metadata = {
            "source": str(p),
            "filename": p.name,
            "parent": p.parent.name,
        }
        docs.append(Document(page_content=text, metadata=metadata))
    return docs


def split_documents(
    docs: List[Document],
    chunk_size: int,
    chunk_overlap: int,
) -> List[Document]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=[
            "\n## ", "\n### ", "\n#### ",
            "\n- ", "\n* ", "\n1. ",
            "\n\n", "\n", " ", ""
        ],
    )
    return splitter.split_documents(docs)


def build_embeddings() -> OpenAIEmbeddings:
    # Uses text-embedding-3-large by default; switch to -small if you want cheaper/faster
    return OpenAIEmbeddings(model="text-embedding-3-large")


def save_faiss(store: FAISS, vector_dir: Path, index_name: str):
    out_dir = vector_dir / index_name
    out_dir.mkdir(parents=True, exist_ok=True)
    store.save_local(str(out_dir))
    print(f"✅ Saved FAISS index to: {out_dir.resolve()}")


def load_faiss(vector_dir: Path, index_name: str, embeddings: OpenAIEmbeddings) -> FAISS:
    in_dir = vector_dir / index_name
    return FAISS.load_local(
        str(in_dir),
        embeddings,
        allow_dangerous_deserialization=True,  # needed for local FAISS in many setups
    )


def main():
    load_dotenv()  # so OPENAI_API_KEY can come from a .env file
    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError(
            "OPENAI_API_KEY not found. Put it in a .env file or export it in your shell."
        )

    parser = argparse.ArgumentParser(description="Ingest Notion markdown into FAISS.")
    parser.add_argument("--glob", default=DEFAULT_GLOB, help="Glob to select markdown files inside data/")
    parser.add_argument("--chunk-size", type=int, default=DEFAULT_CHUNK_SIZE)
    parser.add_argument("--chunk-overlap", type=int, default=DEFAULT_CHUNK_OVERLAP)
    parser.add_argument("--rebuild", action="store_true", help="Ignore any existing index and rebuild from scratch.")
    args = parser.parse_args()

    if not DATA_DIR.exists():
        raise FileNotFoundError(f"Data folder not found: {DATA_DIR.resolve()}")

    md_paths = find_markdown_files(DATA_DIR, args.glob)
    if not md_paths:
        raise FileNotFoundError(
            f"No markdown files matched {DATA_DIR}/{args.glob}. "
            "Export your Notion pages as Markdown and place them in the data/ folder."
        )

    print(f"📄 Found {len(md_paths)} markdown files.")

    # Load and split
    raw_docs = load_documents(md_paths)
    print(f"✂️  Splitting documents into chunks (size={args.chunk_size}, overlap={args.chunk_overlap})...")
    chunks = split_documents(raw_docs, args.chunk_size, args.chunk_overlap)
    print(f"🧩 Created {len(chunks)} chunks.")

    # Build embeddings + FAISS
    embeddings = build_embeddings()

    if not args.rebuild and (VECTOR_DIR / INDEX_NAME).exists():
        # Incremental update: load existing and add new docs
        print("📦 Loading existing FAISS index (incremental update)...")
        store = load_faiss(VECTOR_DIR, INDEX_NAME, embeddings)
        store.add_documents(chunks)
    else:
        # Fresh build
        print("🆕 Building new FAISS index...")
        store = FAISS.from_documents(chunks, embeddings)

    save_faiss(store, VECTOR_DIR, INDEX_NAME)
    print("🎉 Ingestion complete.")


if __name__ == "__main__":
    main()
