import os
import argparse
from google.genai import types
from dotenv import load_dotenv
from google import genai


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("API key not found!")

    print("Hello from my-first-ai!")
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    client = genai.Client(api_key=api_key)
    answer = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages
    )
    if not answer.usage_metadata:
        raise RuntimeError("Gemini's legs gave out!")

    if args.verbose:
        print(
            f"User prompt: {args.user_prompt}\n"
            f"Prompt tokens: {answer.usage_metadata.prompt_token_count}\n"
            f"Response tokens: {answer.usage_metadata.candidates_token_count}\n"
            f"Response:\n"
        )
    print(answer.text)


if __name__ == "__main__":
    main()
