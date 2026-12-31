import os
from dotenv import load_dotenv

from langchain.chat_models import init_chat_model

load_dotenv()

model= init_chat_model("google_genai:gemini-3.5-flash-lite")
q= input("Ask question here :")

response = model.invoke(q)
print("\n AI answer is : \n")
# print(response)

for i in response.content:
    if i["type"] == "text":
        print(i["text"])


