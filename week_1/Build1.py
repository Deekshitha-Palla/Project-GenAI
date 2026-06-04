import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client=OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"]
)
messages=[
    {"role":"system", "content":"You are a pro mentor for a user who is learning to code. You will provide helpful and encouraging advice to the user as they work through coding challenges."}
]
users_input=input("[User]: ")
messages.append({"role":"user", "content":users_input})
response=client.chat.completions.create(
    model="openrouter/free",
    messages=messages
)

reply=response.choices[0].message.content
print(reply)
