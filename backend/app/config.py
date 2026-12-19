
from dotenv import load_dotenv
import os

# 加载环境变量
load_dotenv()

class Settings:
    LLM_MODEL = os.getenv("LLM_MODEL")
    LLM_API_KEY = os.getenv("LLM_API_KEY")
    LLM_BASE_URL = os.getenv("LLM_BASE_URL")

    EMBEDDING_BASE_URL = os.getenv("EMBEDDING_BASE_URL")
    EMBEDDING_API_KEY = os.getenv("EMBEDDING_API_KEY")
    EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL")
    EMBEDDING_DIM = int(os.getenv("EMBEDDING_DIM"))

    MILVUS_URI = os.getenv("MILVUS_URI")
    MILVUS_COLLECTION = os.getenv("MILVUS_COLLECTION")


settings = Settings()