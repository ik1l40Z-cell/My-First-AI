import os
import json
import argparse
from dotenv import load_dotenv
from openai import OpenAI
from config import MAX_TOKEN, MAX_LOOPS
from prompts import system_prompt
from call_function import available_functions, call_function


def content_gen(
    client: OpenAI,
    messages: list[dict],
    verbose: bool,
    tk_usage: dict[str, int],
) -> str | None:

    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
        max_tokens=MAX_TOKEN,
    )
    tk_usage["prompt"] += response.usage.prompt_tokens
    tk_usage["response"] += response.usage.completion_tokens
    if not response.usage:
        raise RuntimeError("0P&AI fumbled!")

    result = response.choices[0].message
    messages.append(result)

    if not result.tool_calls:
        return result.content

    for tool_call in result.tool_calls:
        tool_usage = call_function(tool_call, verbose)
        messages.append(tool_usage)
        if tool_usage["content"] == "":
            raise Exception("this tool returned empty handed")
        if verbose:
            print(f"-> {tool_usage['content']}")

    return None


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

    count_it = 0
    totals_tk = {"prompt": 0, "response": 0}
    for _ in range(MAX_LOOPS):
        count_it += 1
        try:
            answer = content_gen(client, messages, args.verbose, totals_tk)
            if answer:
                if args.verbose:
                    print(
                        f"User prompt: {args.user_prompt}\n"
                        f"Prompt tokens: {totals_tk['prompt']}\n"
                        f"Response tokens: {totals_tk['response']}\n"
                        f"Number of Iterations: {count_it}\n"
                        f"Response:\n"
                    )
                print(answer)
                return
        except Exception as e:
            print(f"Error: {e}")
            sys.exit(1)

    print(f"Maximum iterations reached after {MAX_LOOPS} loops. Canceling process !")
    sys.exit(1)


if __name__ == "__main__":
    main()
