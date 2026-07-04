import os
import json
import argparse
from dotenv import load_dotenv
from openai import OpenAI
from config import MAX_TOKEN
from prompts import system_prompt
from call_function import available_functions
from call_function import call_function


def main():
    load_dotenv()
    api_key = os.environ.get("OPENAI_API_KEY")
    if api_key is None:
        raise RuntimeError("API key not found!")

    print("Hello from my-first-ai!")
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

    args = parser.parse_args()
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt}
    ]

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key
    )
    answer = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
        max_tokens=MAX_TOKEN,
    )
    if not answer.usage:
        raise RuntimeError("0P&AI fumbled!")

    if args.verbose:
        print(
            f"User prompt: {args.user_prompt}\n"
            f"Prompt tokens: {answer.usage.prompt_tokens}\n"
            f"Response tokens: {answer.usage.completion_tokens}\n"
            f"Response:\n"
        )
    result = answer.choices[0].message
    if not result.tool_calls:
        print(result.content)
        return

    for tool_call in result.tool_calls:
        tool_result = call_function(tool_call, args.verbose)
        if tool_result["content"] == "":
            raise Exception("this tool returned empty handed")
        if args.verbose:
            print(f"-> {tool_result['content']}")


if __name__ == "__main__":
    main()
