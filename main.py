import os
import argparse
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key == None:
    raise RuntimeError("helpful message")

client = genai.Client(api_key=api_key)

def main():
    #print("Hello from aiagent!")
    user_prompt = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
    print(f"User prompt: {user_prompt}")

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_prompt
        )
    
    prompt_tokens = response.usage_metadata.prompt_token_count
    response_tokens = response.usage_metadata.candidates_token_count

    print(f"Prompt tokens: {prompt_tokens}\nResponse tokens: {response_tokens}")
    print(f"Response: \n{response.text}")

if __name__ == "__main__":
    main()
