import streamlit as st
from document_loader import load_uploaded_file, chunk_pages
from retrieval import TfidfRetriever
from llm import answer_with_context
from database import init_db, save_chat, get_history

st.set_page_config(page_title="Enterprise Document Assistant", page_icon="📚", layout="wide")
init_db()
st.title("📚 Enterprise Document Intelligence")
st.caption("Upload business documents, retrieve relevant passages and ask questions with source references.")

if "chunks" not in st.session_state:
    st.session_state.chunks = []
if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("Knowledge base")
    uploads = st.file_uploader(
        "Upload documents",
        type=["pdf", "docx", "txt", "md"],
        accept_multiple_files=True
    )
    if st.button("Process documents", type="primary", use_container_width=True):
        if not uploads:
            st.error("Upload at least one document.")
        else:
            try:
                pages = []
                for file in uploads:
                    pages.extend(load_uploaded_file(file))
                st.session_state.chunks = chunk_pages(pages)
                st.session_state.messages = []
                st.success(f"Processed {len(uploads)} file(s) into {len(st.session_state.chunks)} chunks.")
            except Exception as exc:
                st.error(f"Document processing failed: {exc}")
    st.caption("Local retrieval uses TF-IDF. Add a Groq key in .env to enable LLM-generated answers.")
    if st.button("Clear current knowledge base"):
        st.session_state.chunks = []
        st.session_state.messages = []
        st.rerun()

if st.session_state.chunks:
    st.success(f"Knowledge base ready: {len(st.session_state.chunks)} chunks")
else:
    st.info("Upload PDF, DOCX, TXT or Markdown documents in the sidebar and click Process documents.")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("sources"):
            with st.expander("Retrieved sources"):
                for source in msg["sources"]:
                    st.markdown(f"**{source['source']} — page {source['page']}** (similarity {source['score']:.3f})")
                    st.caption(source["text"][:500])

question = st.chat_input("Ask a question about your uploaded documents...")
if question:
    if not st.session_state.chunks:
        st.warning("Process documents before asking a question.")
    else:
        st.session_state.messages.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.markdown(question)
        with st.chat_message("assistant"):
            with st.spinner("Searching documents and preparing an answer..."):
                retriever = TfidfRetriever(st.session_state.chunks)
                sources = retriever.search(question, k=4)
                answer = answer_with_context(question, sources)
                st.markdown(answer)
                if sources:
                    with st.expander("Retrieved sources"):
                        for source in sources:
                            st.markdown(f"**{source['source']} — page {source['page']}** (similarity {source['score']:.3f})")
                            st.caption(source["text"][:500])
        st.session_state.messages.append({"role": "assistant", "content": answer, "sources": sources})
        save_chat(question, answer)

with st.expander("Saved chat history (SQLite)"):
    history = get_history()
    if history:
        for q, a, created in history:
            st.markdown(f"**{created} — Q:** {q}")
            st.write(a[:700])
            st.divider()
    else:
        st.caption("No saved questions yet.")
