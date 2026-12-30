import os 
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq


load_dotenv()



my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable not set")

client =Groq(api_key=my_api_key)


model ="openai/gpt-oss-120b"

role = "user"
prompt1= "Write a poem about the beauty of time."
prompt2 = "Write a linear roadmap for learning Python."
prompt3 = "Write me an essay about content creation in humanised language."

prompts = [prompt1, prompt2, prompt3]

for prompt in prompts:
    message = {
        "role": role,
        "content": prompt
    }
    messages = [message]
    response = client.chat.completions.create(model = model, messages = messages,max_tokens=2000)
    usage= response.usage
    print(f"Prompt: {prompt}-->your tokens: {usage.prompt_tokens}, completion tokens: {usage.completion_tokens}, total tokens: {usage.total_tokens}, Finish Reason:{response.choices[0].finish_reason}")
    print(response.choices[0].message.content)

#print(response) 

#answer = response.choices[0].message.content 

