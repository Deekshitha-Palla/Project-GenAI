import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client=OpenAI(
    base_url= "https://openrouter.ai/api/v1",
    api_key= os.environ["OPENROUTER_API_KEY"]
)

def run_chatbot():
    """
    A terminal chatbot that holds a coherent multi-turn conversation.

    Your implementation should:
    - Start with a system message that sets the assistant's behaviour.
    - Maintain a `messages` list with alternating user/assistant turns.
    - Append the assistant's reply to `messages` after each call.
    - Resend the full history on every API call.
    - Allow the user to type 'exit' or 'quit' to end the session.

    Stretch:
    - Add a '/reset' command that clears history so you can feel context loss live.
    - Add a '/tokens' command that prints response.usage after the last call.
    """
    messages = [
        {"role": "system", "content": "You are a helpful assistant."}
    ]

    print("Chat started. Type 'exit' to quit.\n")
    
    def summary(messages, client):
        summarized_response=client.chat.completions.create(model="openrouter/free",messages=messages,temperature=0.7,top_p=0.9)
        messages=[{"role": "system", "content": "You are a helpful assistant."}]
        messages.append({"role": "user", "content":summarized_response.choices[0].message.content})
        return messages
    used_total_tokens=0
    while True:
        # TODO: take user input
        user_input = input("[User]: ")
        if user_input.lower()=="exit" or user_input.lower()=="quit": 
            print("Good bye! catch you soon!!")
            break
        # TODO: extract the assistant's reply
        # TODO: summarizing the content if the tokens limit gets exceeding
        if(used_total_tokens>3000):
            messages=summary(messages,client)
        # TODO: append the user turn to messages
        messages.append({"role": "user", "content":user_input})     
        # TODO: call the API with the full messages list
        try:
            response=client.chat.completions.create(
                model="openrouter/free",
                messages=messages,
                temperature=1.2,
                top_p=0.95,
                stream=True,
                stream_options={"include_usage": True},
            )
        except Exception as e:
            print("Error calling the API:try again", e)
            continue

        print("[Assistant]: ", end="", flush=True)
        reply = ""
        usage = None
        for chunk in response:
            if hasattr(chunk, 'usage') and chunk.usage is not None:
                usage = chunk.usage
                continue
            if not chunk.choices:
                continue
            token = chunk.choices[0].delta.content
            if token is not None:
                print(token, end="", flush=True)
                reply+=token
        print()
        # TODO: append the assistant turn to messages
        messages.append({"role": "assistant", "content":reply})  
        # TODO: print the reply
        if usage is not None:
            used_total_tokens=usage.total_tokens
            print(f"Prompt tokens:     {usage.prompt_tokens}")
            print(f"Completion tokens: {usage.completion_tokens}")
            print(f"Total tokens:      {usage.total_tokens}")
        else:
            print("Usage data unavailable")

if __name__ == "__main__":
    run_chatbot()
