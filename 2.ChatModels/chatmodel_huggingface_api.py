import os
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEndpoint

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="google/flan-t5-large",
    huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_API_TOKEN")
)

result = llm.invoke("What is the capital of India?")

print(result)

# You’ve hit all real-world problems:

# Env issues ✅
# Token issues ✅
# Permissions ✅
# Model compatibility ✅
# Provider availability ❗ ← THIS ONE