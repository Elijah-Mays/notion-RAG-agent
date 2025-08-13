import os
import sys
from pathlib import Path
from typing import List, Tuple

import streamlit as st
from dotenv import load_dotenv

# LangChain / OpenAI
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

# Allow importing our ingest script if the user hits "Rebuild index"
ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.append(str(SRC_DIR))

try:
    import ingest as ingest_mod  # type: ignore
except Exception:
    ingest_mod = None

load_dotenv()  # read .env locally if present

VECTOR_DIR = ROOT / "vectorstore"
INDEX_NAME = "notion_faiss"
INDEX_PATH = VECTOR_DIR / INDEX_NAME

# ---------- helpers ----------
@st.cache_resource(show_spinner=False)
def get_embeddings():
    # Use the same model you used during ingestion
    return OpenAIEmbeddings(model="text-embedding-3-large")

@st.cache_resource(show_spinner=False)
def load_faiss() -> FAISS:
    embeddings = get_embeddings()
    if not INDEX_PATH.exists():
        raise FileNotFoundError(
            f"FAISS index not found at {INDEX_PATH}. Run ingestion first."
        )
    return FAISS.load_local(
        str(INDEX_PATH),
        embeddings,
        allow_dangerous_deserialization=True,
    )


def find_line_number(md_path: Path, snippet: str) -> int | None:
    """Best-effort: find the first line number where `snippet` occurs in the file."""
    try:
        text = md_path.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return None
    # Try to match on a shortened snippet to improve chances
    probe = snippet.strip()
    if len(probe) > 160:
        probe = probe[:160]
    idx = text.find(probe)
    if idx == -1:
        return None
    return text[:idx].count("\n") + 1


def format_sources(docs) -> List[Tuple[str, str, float, int | None]]:
    rows = []
    for d in docs:
        meta = d.metadata or {}
        source = meta.get("source") or meta.get("file") or "(unknown)"
        score = float(meta.get("score", 0.0))  # we may add scores later
        path = Path(source)
        line = find_line_number(path, d.page_content)
        rows.append((path.name, d.page_content.strip(), score, line))
    return rows


# ---------- UI ----------
st.set_page_config(page_title="Notion RAG", page_icon="📚", layout="wide")
st.title("📚 Notion RAG – Streamlit Demo")
st.caption("Local FAISS over exported Notion Markdown. Built with LangChain + OpenAI.")

# Sidebar controls
with st.sidebar:
    st.header("Controls")
    rebuild = st.button("Rebuild index (runs ingest.py)")
    top_k = st.slider("Results (k)", min_value=1, max_value=10, value=3, step=1)
    temperature = st.slider("Temperature", 0.0, 1.0, 0.2, 0.1)
    model_name = st.text_input(
        "Chat model", value="gpt-4o-mini", help="Any chat model available to your key"
    )

if rebuild:
    if ingest_mod is None:
        st.error("ingest.py not importable. Make sure it exists in src/.")
    else:
        with st.spinner("Rebuilding FAISS index..."):
            try:
                ingest_mod.main()  # uses defaults; reads your .env and data/
                st.success("Index rebuilt. Reloading store…")
                load_faiss.clear()
            except Exception as e:
                st.exception(e)

# Load vector store
try:
    store = load_faiss()
except Exception as e:
    st.error(str(e))
    st.stop()

retriever = store.as_retriever(search_kwargs={"k": 8})

# Chat state
if "history" not in st.session_state:
    st.session_state.history = []  # list[(role, content)]

for role, content in st.session_state.history:
    with st.chat_message(role):
        st.markdown(content)

question = st.chat_input("Ask about my notes…")
if question:
    st.session_state.history.append(("user", question))
    with st.chat_message("user"):
        st.markdown(question)

    with st.spinner("Retrieving context and generating answer…"):
        # Retrieve documents
        docs = retriever.get_relevant_documents(question)
        # Keep the top_k for display
        top_docs = docs[:top_k]

        # Build the prompt
        context = "\n\n".join([d.page_content for d in top_docs])
        system = (
            "You are a helpful assistant that answers strictly based on the provided "
            "context. If the answer is not in the context, say you don't know and "
            "suggest what note to read. Cite sources succinctly."
        )
        user_prompt = (
            f"Question: {question}\n\nContext from notes:\n{context}\n\n"
            "Answer in a few sentences, then list 1-3 short citations."
        )

        llm = ChatOpenAI(model=model_name, temperature=temperature)
        resp = llm.invoke([{"role": "system", "content": system}, {"role": "user", "content": user_prompt}])
        answer = resp.content if hasattr(resp, "content") else str(resp)

    with st.chat_message("assistant"):
        st.markdown(answer)

        # Sources
        st.subheader("Sources")
        for i, (fname, snippet, score, line) in enumerate(format_sources(top_docs), start=1):
            with st.expander(f"{i}. {fname}{f' : line {line}' if line else ''}"):
                st.write(snippet)

    st.session_state.history.append(("assistant", answer))