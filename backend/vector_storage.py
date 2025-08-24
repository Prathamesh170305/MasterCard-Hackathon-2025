import os
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from config import EMBEDDING_MODEL, VECTORSTORE_DIR

embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)

def save_vectorstore(vectorstore, index_name="faiss_index"):
    path = os.path.join(VECTORSTORE_DIR, index_name)
    os.makedirs(VECTORSTORE_DIR, exist_ok=True)
    vectorstore.save_local(path)
    print(f"✅ Vectorstore saved at {path}")

def load_vectorstore(index_name="faiss_index"):
    path = os.path.join(VECTORSTORE_DIR, index_name)
    if not os.path.exists(path):
        raise FileNotFoundError(f"No vectorstore at {path}")
    return FAISS.load_local(path, embeddings, allow_dangerous_deserialization=True)
