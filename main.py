import os, argparse, json, sys
from dotenv import load_dotenv
from openai import OpenAI, RateLimitError
from prompts import system_prompt
from call_function import available_functions, call_function


def main():
    load_dotenv()
    api_key = os.environ.get("NEMOTRON3_API_KEY")
    if api_key is None:
        raise RuntimeError("No API Key found")
    client = OpenAI(
        base_url="https://integrate.api.nvidia.com/v1",
        api_key=api_key,
    )
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    # Now we can access `args.user_prompt`

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]
    for _ in range(20):
        message = model_calls(client=client, messages=messages, args=args)
        messages.append(message)
        if message.tool_calls:
            for tool_call in message.tool_calls:
                result_message = call_function(tool_call)
                messages.append(result_message)
        else:
            print(f"{message.content}")
            return
    print(
        "Error: Max loop limit reached without reaching a conclusion.",
        file=sys.stderr,
    )
    sys.exit(1)


def model_calls(client, messages, args):
    try:
        response = client.chat.completions.create(
            model="nvidia/nemotron-3-ultra-550b-a55b",
            messages=messages,
            temperature=0,
            tools=available_functions,
        )
    except RateLimitError:
        print(
            "FREE API RATE LIMIT REACHED: TRY AGAIN TOMORROW AFTER 5:30AM.",
            file=sys.stderr,
        )
        sys.exit("Error: system exited due to no more API credit.")
    if response.usage is None:
        raise RuntimeError("API request failed.")
    if args.verbose is True:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
    return response.choices[0].message


main()
