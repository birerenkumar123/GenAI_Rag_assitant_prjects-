from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class TfidfRetriever:
    """Lightweight local semantic-ish retrieval baseline using TF-IDF similarity."""
    def __init__(self, chunks):
        if not chunks:
            raise ValueError("No document chunks available.")
        self.chunks = chunks
        self.vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
        self.matrix = self.vectorizer.fit_transform([c["text"] for c in chunks])

    def search(self, query, k=4):
        q = self.vectorizer.transform([query])
        scores = cosine_similarity(q, self.matrix).flatten()
        indices = scores.argsort()[::-1][:k]
        return [
            {**self.chunks[i], "score": float(scores[i])}
            for i in indices if scores[i] > 0
        ]
