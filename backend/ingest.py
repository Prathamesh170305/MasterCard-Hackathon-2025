import os
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from config import EMBEDDING_MODEL, CHUNK_SIZE, CHUNK_OVERLAP
from vector_storage import save_vectorstore

def load_documents(data_dir="data"):
    docs = []
    if not os.path.exists(data_dir):
        return docs
    for file in os.listdir(data_dir):
        if file.endswith(".pdf"):
            loader = PyPDFLoader(os.path.join(data_dir, file))
            docs.extend(loader.load())
    return docs

def chunk_documents(documents):
    splitter = RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP)
    return splitter.split_documents(documents)

def create_vectorstore(chunks):
    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
    vectorstore = FAISS.from_documents(chunks, embeddings)
    save_vectorstore(vectorstore)

if __name__ == "__main__":
    docs = load_documents("data")
    if not docs:
        print("No PDFs found in data/")
        exit()
    chunks = chunk_documents(docs)
    print(f"Chunks: {len(chunks)}")
    create_vectorstore(chunks)
