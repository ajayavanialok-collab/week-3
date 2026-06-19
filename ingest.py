import hashlib
import math
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_core.embeddings import Embeddings

PDF_PATH = "data/git_cheats.pdf"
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


loader = PyPDFLoader(PDF_PATH)
documents = loader.load()

print("PDF loaded successfully")
print("Pages loaded:", len(documents))

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = splitter.split_documents(documents)

print("Chunks created:", len(chunks))

embeddings = SimpleHashEmbeddings()

db = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory=DB_PATH
)

print("Vector store created successfully")