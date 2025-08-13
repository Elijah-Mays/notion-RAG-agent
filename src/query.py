from pathlib import Path
import argparse
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv()

ROOT = Path(__file__).resolve().parents[1]
INDEX_PATH = ROOT / "vectorstore" / "notion_faiss"

def main():
    parser = argparse.ArgumentParser(description="Query the Notion FAISS index")
    parser.add_argument("question", type=str, help="Your question")
    parser.add_argument("--k", type=int, default=3, help="Number of source chunks")
    parser.add_argument("--model", type=str, default="gpt-4o-mini")
    args = parser.parse_args()

    embeddings = OpenAIEmbeddings(model="text-embedding-3-large")
    store = FAISS.load_local(str(INDEX_PATH), embeddings, allow_dangerous_deserialization=True)
    docs = store.as_retriever(search_kwargs={"k": args.k}).get_relevant_documents(args.question)

    context = "\n\n".join(d.page_content for d in docs)
    system = "Answer using only the context. If unknown, say so. Keep it concise."
    user_prompt = f"Question: {args.question}\n\nContext:\n{context}"

    llm = ChatOpenAI(model=args.model, temperature=0.2)
    resp = llm.invoke([{"role":"system","content":system},{"role":"user","content":user_prompt}])
    print("\nAnswer:\n", resp.content)
    print("\nSources:")
    for i, d in enumerate(docs, 1):
        print(f" {i}.", d.metadata.get("source", "(unknown)"))

if __name__ == "__main__":
    main()