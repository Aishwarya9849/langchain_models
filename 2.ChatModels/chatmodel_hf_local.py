# previously we not downloaded on local machine, we had made api calls
# now we will downlad locally and work
from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline
import os

os.environ['HF_HOME'] = '/Users/aishwarya/huggingface_cache'

llm = HuggingFacePipeline.from_model_id(
    model_id='TinyLlama/TinyLlama-1.1B-Chat-v1.0',
    task='text-generation',
    pipeline_kwargs=dict(
        temperature=0.5,
        max_new_tokens=100
    )
)
model = ChatHuggingFace(llm=llm)

result = model.invoke("What is the capital of India")

print(result.content)

# No API key needed
# ✔ Runs locally
# ✔ Uses your CPU/GPU

# Inside it, you’ll see structure like:

# huggingface_cache/
#  ├── hub/
#  │    ├── models--TinyLlama--TinyLlama-1.1B-Chat-v1.0/
#  │    │     ├── snapshots/
#  │    │     │     ├── (model files here)
#  │    │     ├── config.json
#  │    │     ├── tokenizer.json
#  │    │     ├── model.safetensors  ← 🔥 main model (~2GB)