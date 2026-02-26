import numpy as np

class VectorStore:
    def __init__(self):
        self.vectors = []
        self.texts = []

    def add(self, embedding, text):
        self.vectors.append(np.array(embedding))
        self.texts.append(text)

    def cosine_similarity(self, vec1, vec2):
        return np.dot(vec1, vec2) / (
            np.linalg.norm(vec1) * np.linalg.norm(vec2)
        )

    def search(self, query_embedding, top_k=3, threshold=0.75):
        scores = []
        query_vec = np.array(query_embedding)

        for i, vec in enumerate(self.vectors):
            score = self.cosine_similarity(query_vec, vec)
            scores.append((score, self.texts[i]))

        scores.sort(reverse=True)
        filtered = [s for s in scores if s[0] >= threshold]

        return filtered[:top_k]