Notion RAG Agent

🎥 Demo Video

[![Watch the demo](https://cdn.loom.com/sessions/thumbnails/8a4198afa0054cb6a5d76127c2955f54-baccf3564d42848c-full-play.gif)](https://www.loom.com/share/8a4198afa0054cb6a5d76127c2955f54?sid=97d560e2-ce16-45cf-82ee-7b1465279c79)



A Retrieval-Augmented Generation (RAG) system that lets you query your Notion notes like a personal AI assistant.

It indexes exported Notion markdown files, stores them in a local FAISS vector database, and uses an LLM to answer questions with relevant context from your notes.





🚀 Features
Search Your Notes with AI – Ask natural language questions and get answers grounded in your Notion content.

Fast Retrieval – Uses embeddings + FAISS for quick lookups.

Context-Aware – Pulls the most relevant sections before sending to the LLM.

Easy to Update – Drop new .md files into data/ and re-run ingestion.




📂 Project Structure

notion-RAG-agent/
│── data/                # Exported Notion markdown files
│── src/                 
│   ├── ingest.py         # Processes markdown files and stores embeddings
│   ├── app.py            # Streamlit UI for querying notes
│── vectorstore/          # Local FAISS index files (gitignored)
│── requirements.txt      # Python dependencies
│── README.md             # Project documentation
│── .env                  # Environment variables (gitignored)




🛠 Installation
Clone the repo

git clone https://github.com/Elijah-Mays/notion-RAG-agent.git
cd notion-RAG-agent
Install dependencies

pip install -r requirements.txt
Set environment variables
Create a .env file in the project root with:


OPENAI_API_KEY=your_api_key_here
Export your Notion notes
In Notion: Settings & Members → Settings → Export Content

Format: Markdown & CSV

Place exported .md files into the data/ folder



▶️ Usage
Ingest your notes into the vector store: python src/ingest.py --rebuild

Run the Streamlit app:  streamlit run src/app.py


Example query:
Q: What is a RAG system?  
A: A Retrieval-Augmented Generation system retrieves context from stored documents and augments LLM responses with that information.



📦 Tech Stack
LangChain – RAG framework

FAISS (CPU) – Local vector database

Streamlit – Interactive UI

OpenAI GPT-4o-mini – LLM backend

tiktoken – Token counting

python-dotenv – Environment variable management




📌 Notes
The vectorstore/ directory and .env file are gitignored.

This project is intended for local use to avoid unnecessary API costs.

You can swap FAISS for other vector DBs like Pinecone or Chroma.


