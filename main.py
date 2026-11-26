import argparse
import os
import json
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions, call_function

def main():
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")

    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY is not set in the environment variables.")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]

    if not args.user_prompt.strip():
        raise ValueError("User prompt cannot be empty.")

    max_iterations = 20
    total_prompt_tokens = 0
    total_completion_tokens = 0

    for _ in range(max_iterations):
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_functions, # type: ignore
        )

        message = response.choices[0].message
        messages.append(message)

        if not response.usage:
            raise RuntimeError("Response usage information is missing.")

        total_prompt_tokens += response.usage.prompt_tokens
        total_completion_tokens += response.usage.completion_tokens

        if message.tool_calls:
            for tool_call in message.tool_calls:
                result_message = call_function(tool_call, args.verbose)
                messages.append(result_message)
                print(f"-> {result_message['content']}")
        else:
            if message.content is not None:
                print(f"Response: {message.content}")
            break
    else:
        print(f"Agent did not produce a final response after {max_iterations} iterations.")
        raise SystemExit(1)

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {total_prompt_tokens}")
        print(f"Response tokens: {total_completion_tokens}")



if __name__ == "__main__":
    main()
