import os
from sys import prefix

from dotenv import load_dotenv
from langchain_classic.chains.constitutional_ai.prompts import examples
from langchain_core.prompts import FewShotPromptTemplate,PromptTemplate
from langchain_openai import ChatOpenAI
from openai import models, api_key, base_url

load_dotenv()

model = ChatOpenAI(
    model = "deepseek-v4.1-flash",
    api_key = os.getenv("DASHSCOPE_API_KEY"),
    base_url = "https://maas.qianwenaiapi.com/compatible-mode/v1"
)

example_template = PromptTemplate.from_template("单词: {word}, 近义词: {sword}")

examples_data = [
    {"word" : "hello", "sword": "hi"},
    {"word" : "dark", "sword": "black"}
]
few_shot_template = FewShotPromptTemplate(
    example_prompt=example_template,
    examples = examples_data,
    prefix = "告知我单词的近义词，我提供如下示例：",
    suffix = "基于前面的实例告诉我，{input_word}的近义词是？",
    input_variables = ['input_word']
)

prompt_text = few_shot_template.invoke({"input_word": "huge"}).to_string()

print(model.invoke(prompt_text).content)

