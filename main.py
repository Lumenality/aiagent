import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_functions import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key == None:
    raise RuntimeError("helpful message")

client = genai.Client(api_key=api_key)

def main():
    #print("Hello from aiagent!")
    
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    model_name = "gemini-2.5-flash"
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    # Now we can access `args.user_prompt`
    response = client.models.generate_content(
        model=model_name,
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt),
    )
    
    prompt_tokens = response.usage_metadata.prompt_token_count
    response_tokens = response.usage_metadata.candidates_token_count
    function_results = []
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {prompt_tokens}\nResponse tokens: {response_tokens}")
    if isinstance(response.function_calls,list):
        for function_call in response.function_calls:
            function_call_result = call_function(function_call)
            if function_call_result.parts is None:
                raise Exception("function parts are None")
            if function_call_result.parts[0].function.response is None:
                raise Exception("parts[0] is None (not object)")
            if function_call_result.parts[0].function_response.response is None:
                raise Exception("function resutl is None")
            function_results.append(function_call_result.types.Content.parts[0])
            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
    else:
        print(f"Response: \n{response.text}")

if __name__ == "__main__":
    main()
