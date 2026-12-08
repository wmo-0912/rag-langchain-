import os

from dotenv import load_dotenv
from langchain_community.embeddings import DashScopeEmbeddings

load_dotenv()
model = DashScopeEmbeddings(model = "text-embedding-v3",dashscope_api_key = os.getenv("DASHSCOPE_API_KEY"))

print(model.embed_query("i love you"))