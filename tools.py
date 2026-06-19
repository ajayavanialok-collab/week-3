import hashlib
import math
from langchain_chroma import Chroma
from langchain_core.embeddings import Embeddings

DB_PATH = "vector_store"


class SimpleHashEmbeddings(Embeddings):
    def __init__(self, size=384):
        self.size = size

    def _embed(self, text):
        vector = [0.0] * self.size
        words = text.lower().split()

        for word in words:
            h = int(hashlib.md5(word.encode()).hexdigest(), 16)
            vector[h % self.size] += 1.0

        norm = math.sqrt(sum(x * x for x in vector))

        if norm == 0:
            return vector

        return [x / norm for x in vector]

    def embed_documents(self, texts):
        return [self._embed(text) for text in texts]

    def embed_query(self, text):
        return self._embed(text)


def get_relevant_context(question, k=3):
    embeddings = SimpleHashEmbeddings()

    db = Chroma(
        persist_directory=DB_PATH,
        embedding_function=embeddings
    )

    results = db.similarity_search(question, k=k)

    context = "\n\n".join([doc.page_content for doc in results])

    return context