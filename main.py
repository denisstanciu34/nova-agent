import os
import argparse
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
#check if there is errors with the api key
if api_key == None:
    raise RuntimeError("Enviroment variable wasn't found")

client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=api_key,)

#--------------
#Catching the user prompt from consoole as uv run main.py "prompt"
parser = argparse.ArgumentParser(description="Nova Agent")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()



messages=[ {"role": "user", "content": args.user_prompt}]

response = client.chat.completions.create(
    model = "openrouter/free",
    messages= messages,
)

#check if there is failed api req
if response.usage == None:
    raise RuntimeError("Failed API request")

#------------------------
#printing area 
if args.verbose:
    print(f"User prompt: {args.user_prompt}")
    print(f"Prompt tokens: {response.usage.prompt_tokens}")
    print(f"Response tokens: {response.usage.completion_tokens}")
    print(response.choices[0].message.content)
else:
    print(response.choices[0].message.content)