import os 
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

#load_dotenv() will store and load the groq api key from the .env file in the root directory of the project 
# and qdrant api key from the .env file in the root directory of the project
#and qrant url
load_dotenv()


#my api key variable is set to the value of the GROQ_API_KEY environment variable
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable not set")

client =Groq(api_key=my_api_key)

#model will be set to the value of the MODEL environment variable
model ="openai/gpt-oss-120b"

#message -> role and content

role = "user"
prompt = "Write a poem about the beauty of time."

message = {
    "role": role,
    "content": prompt
}

messages = [message] # messages is a list that contains the message dictionary

#response

response = client.chat.completions.create(model = model, messages = messages)

print(response) #print the response from the groq api

answer = response.choices[0].message.content #extract the content of the first choice from the response
print(answer) #print the answer

