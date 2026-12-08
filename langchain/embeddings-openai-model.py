import os

from dotenv import load_dotenv
from langchain_openai.embeddings import OpenAIEmbeddings

load_dotenv()
model = OpenAIEmbeddings(
    model = "text-embedding-v3",
    api_key = os.getenv("DASHSCOPE_API_KEY"),
    base_url = "https://maas.qianwenaiapi.com/compatible-mode/v1",
    check_embedding_ctx_length=False
)

print(model.embed_query("qqq"))
print(model.embed_documents(["qqq", "www", "eee"]))