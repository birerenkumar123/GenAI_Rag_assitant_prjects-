from config import GROQ_API_KEY, GROQ_MODEL

def answer_with_context(question, sources):
    context = "\n\n".join(
        f"[Source: {s['source']}, page {s['page']}]\n{s['text']}"
        for s in sources
    )
    if not context:
        return "I could not find relevant information in the uploaded documents."
    if GROQ_API_KEY:
        try:
            from langchain_groq import ChatGroq
            model = ChatGroq(api_key=GROQ_API_KEY, model=GROQ_MODEL, temperature=0.1)
            prompt = (
                "Answer the question using only the supplied document context. "
                "If the answer is not present, say you cannot find it in the documents. "
                "Cite source filename and page where possible.\n\n"
                f"CONTEXT:\n{context[:14000]}\n\nQUESTION: {question}"
            )
            return str(model.invoke(prompt).content)
        except Exception as exc:
            fallback_note = f"\n\n(LLM unavailable: {exc})"
    else:
        fallback_note = "\n\n(Add GROQ_API_KEY to .env for natural-language generation.)"
    # Safe deterministic fallback: surface the most relevant retrieved excerpts.
    excerpts = "\n\n".join(
        f"**{s['source']} — page {s['page']}**\n{s['text'][:900]}"
        for s in sources[:3]
    )
    return "I found these relevant passages. Review them to answer the question:\n\n" + excerpts + fallback_note
