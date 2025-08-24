import os
from dotenv import load_dotenv
load_dotenv()

#GOOGLE_API_KEY = 'AIzaSyC5IqrYyN1lyi56cgCvN7IwJXfkpxYdmA0'
if not GOOGLE_API_KEY:
    raise ValueError("❌ GOOGLE_API_KEY is missing in .env!")

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
VECTORSTORE_DIR = "vectorstore"
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200
GEMINI_MODEL_NAME = "gemini-1.5-flash"
