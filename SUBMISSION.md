# WEEK-1 OF GEN-AI project.
## Objective: To build the robust multi-turn conversational assistant with given specific fuctions.

### To develop the robust chat assistant, following strategy is adopted ensuring modularity,security and context management;

> Step-1: Using openrouter creating unique API key and storing in .env file for safety.
> - Why openrouter?- It is the unified gateway through which we can access to every major LLM using its single API standardized interface or format.
> - Why storing in .env file?- This practice helps us in isolating the sensitive credentials from the source code as such to prevent the accidental exposure to version control system.

> Step-2: Importing the required packages or libraries.
> - importing openai to use the openai sdk as it serves a reliable interface for standardized model interactions  and .dotenv packages to use the API key.

> Step-3: Raw API function call vs client SDK vs Agentic SDK.
> - What is the purpose of including them?- These act as a bridge in between the code(in my local machine) to communicate with the model provider's servers.
> - Although all three serve the same purpose, I used SDK instead of raw http requests because;
>> - SDK is a inbuilt kit which can directly used in connection,increase the readability and easy for debugging rather writing the more lines of code of raw function call.
> - As a beginner i chose client SDK to get familiar with how the things work in the back if we use Agentic SDK.
> Fine-tuned the configuration parameters like temperature or top_k and top_p relevancy and so forth in order to get high-quality or creative responses in various scienarios. I used temperature=1.2 and top_p=0.95 which is the recommended configuration for giving creative responses.

> Step-5: storing all the responses in the message list and updating it after every turn from both ends is adopted to create a continuity in the context memory and prevent losing of context, generate high quality responses.

> Step-6: Included the string prefixes - user,assistant in front of the responses respectively to maintain the compatibility in the chat.
### Checking out the checklist;
> Included the line where we can shift or choose the models without any difficulty which enhances the modularity.

> If statement to exit the loop of conversation.
### Bonus: 
> Learnt about different token types like client,response and total tokens.Also came to know that total_tokens are not cumulative count rather the count of user+response tokens of the last turn.
> If total token limit get hits then we can resolve this in 2 approaches to hold the coherent conversationa and Tokens are being printed at the end of each response.
> - Sliding window(sliding the last N messages).
> - Summarization approach.
>
> The sliding window approach is computationally inexpensive that is low latency however it losses the long-term context.
>
> I used the second approach as it preserves the context of entire conversation relatively but the disadvantage of this approach is high latency on calling the summary funcion.

>Streaming of the response is included by passing the argumet stream=True in client.chat.completions.create() function call, also the usage whiich tracks the token count.
### Extras
> I also included try-exception response to help the user accordingly,if the response is failed to generate due to the model server's traffic.



