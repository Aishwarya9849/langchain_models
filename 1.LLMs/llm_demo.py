from langchain_openai import OpenAI
from dotenv import load_dotenv
load_dotenv()
#loading the apenai api
llm=OpenAI(model='gpt-3.5-turbo-instruct')
# llm is object 
result=llm.invoke("What is the capital of India")
#giveing query and getting the result
print(result)