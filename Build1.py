import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client=OpenAI(
    base_url="https://api.openai.com/v1",
    api_key=os.getenv("OPENAPI_KEY")
)
messages=[
    {"role":"system", "content":"You are a pro mentor for a user who is learning to code. You will provide helpful and encouraging advice to the user as they work through coding challenges."}
]
users_input=input()
messages.append({"role":"user", "content":users_input})
response=client.chat.completions.create(
    model="openrouter/freeform-2024-06-06",
    messages=messages
)
print(response)
reply=response.choices[0].message.content
print(reply)
