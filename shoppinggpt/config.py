# config.py
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings

PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

DATA_PRODUCT_PATH = PROJECT_ROOT / "data" / "products.db"
DATA_TEXT_PATH = PROJECT_ROOT / "data" / "policy.txt"
STORE_DIRECTORY = PROJECT_ROOT / "data" / "datastore"


def create_embeddings() -> GoogleGenerativeAIEmbeddings:
    if not GOOGLE_API_KEY:
        raise RuntimeError(
            "GOOGLE_API_KEY is not set. Add it to the project .env file to use chat."
        )
    return GoogleGenerativeAIEmbeddings(
        model="models/embedding-001",
        google_api_key=GOOGLE_API_KEY,
    )