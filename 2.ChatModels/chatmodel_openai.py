from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()
model=ChatOpenAI(model='gpt-4', temperature=0, max_completion_tokens=10)
# model = ChatOpenAI(...)  this looks for OPENAI_API_KEY in .env
# if u name AISHU_OPENAI=sk-xxxx then u should include this in ur code api_key=os.getenv("AISHU_OPENAI")
result=model.invoke("What is the capital of India")
#giveing query and getting the result
print(result)
print(result.content)