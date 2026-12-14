# Enterprise Document Intelligence — GenAI + RAG + Streamlit

A modular document-question-answering application. Streamlit is the only frontend; Python modules handle ingestion, chunking, retrieval, generation and persistence.

## Pipeline
PDF/DOCX/TXT/MD → extraction → overlapping text chunks → TF-IDF retrieval → optional Groq LLM answer → source references → SQLite history.

## Important implementation note
This starter uses TF-IDF retrieval so it is easy to install and understand. TF-IDF is a lexical retrieval baseline, not a neural embedding model. For a production-grade semantic RAG system, replace `retrieval.py` with sentence-transformers embeddings + FAISS or a managed vector database, add reranking and evaluate retrieval quality.

## Run
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
streamlit run app.py
```
On Windows PowerShell, use `copy .env.example .env`.

## Optional LLM
Set `GROQ_API_KEY` in `.env`. Without a key, the app returns the retrieved source excerpts instead of inventing an answer.

## Files
- `app.py`: Streamlit UI
- `document_loader.py`: PDF, DOCX, TXT and Markdown extraction + chunking
- `retrieval.py`: TF-IDF retrieval
- `llm.py`: grounded Groq generation with safe fallback
- `database.py`: SQLite chat history
- `config.py`: environment settings

## Engineering improvements
1. Replace TF-IDF with dense embeddings and FAISS.
2. Add query rewriting, hybrid retrieval and reranking.
3. Add document-level access control and tenant isolation.
4. Add citations with exact page/chunk identifiers.
5. Add tests for ingestion, retrieval and answer grounding.
6. Add Docker, CI and deployment.

## GitHub
```bash
git init
git add .
git commit -m "Build Streamlit enterprise RAG assistant"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/enterprise-rag-assistant.git
git push -u origin main
```
