from langchain_huggingface import HuggingFaceEmbeddings
from config import EMBEDDING_MODEL

class EmbeddingService:
    def __init__(self):
        self.embedding_model = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)

    def embed_text(self, text: str):
        return self.embedding_model.embed_query(text)

    def embed_documents(self, texts: list[str]):
        return self.embedding_model.embed_documents(texts)
