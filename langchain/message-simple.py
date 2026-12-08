import os

from dotenv import load_dotenv
from langchain_openai import  ChatOpenAI


load_dotenv()
api_key = os.getenv("DASHSCOPE_API_KEY")

llm = ChatOpenAI(
    model = "deepseek-v4.1-flash",
    api_key = api_key,
    base_url = "https://maas.qianwenaiapi.com/compatible-mode/v1"
)

messages = [
    # SystemMessage(content = "你是一个话不多的模型")
    ("system","你是一个话不多的模型"),
    # HumanMessage(content="写一首唐诗"),
    ("human", "写一首唐诗"),
    # AIMessage(content="不写"),
    ("ai", "不写"),
    # HumanMessage(content="不写就不写")
    ("human", "不写就不写")
]

res = llm.stream(messages)

for chunk in res:
    print(chunk.content, end = "",flush = True)