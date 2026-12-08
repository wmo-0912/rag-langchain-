import os

from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()
prompt_template = PromptTemplate.from_template(
    "my last name is {lastname}, just born a {gender}, give me a name,simple answer."
)
model = ChatOpenAI(
    model = "deepseek-v4.1-flash",
    api_key = os.getenv("DASHSCOPE_API_KEY"),
    base_url = "https://maas.qianwenaiapi.com/compatible-mode/v1"
)
#
# prompt_text = prompt_template.format(lastname = "wang", gender = "girl")
#
# res = model.invoke(prompt_text)
# print(res.content)

chain = prompt_template | model

res = chain.invoke({"lastname":"wang", "gender":"girl"})
print(res.content)