import os

from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv


load_dotenv()
api_key = os.getenv("DASHSCOPE_API_KEY")
llm = ChatOpenAI(
    model = "deepseek-v4.1-flash",
    api_key = api_key,
    base_url = "https://maas.qianwenaiapi.com/compatible-mode/v1"
)

messages = [
    SystemMessage(content = "你是一个话不多的模型"),
    HumanMessage(content = "写一首唐诗"),
    AIMessage(content = "不写"),
    HumanMessage(content = "不写就不写")
]

response = llm.stream(messages)

for chunk in response:
    print(chunk.content, end="", flush=True)