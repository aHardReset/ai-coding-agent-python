import os
import sys
import time
from dotenv import load_dotenv
import argparse
from dataclasses import dataclass
from prompts import system_prompt
from call_function import available_functions, call_function


from google.genai import Client, types


model = "gemini-2.5-flash"


@dataclass
class UserInteraction:
    prompt: str
    verbose: bool


def get_client():
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("Gemini api key not loaded")
    return Client(api_key=api_key)


def build_user_interaction() -> UserInteraction:
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("--verbose", action="store_true",
                        help="Enable verbose output")
    parser.add_argument("user_prompt", type=str, help="User Prompt")
    args = parser.parse_args()
    return UserInteraction(args.user_prompt, args.verbose)


def ai_turn(messages: list[types.Content], user_interaction: UserInteraction, i: int) -> bool:
    client = get_client()
    response = client.models.generate_content(
        model=model, contents=messages, config=types.GenerateContentConfig(system_instruction=system_prompt, tools=[available_functions]))
    if i == 0 and user_interaction.verbose and response.usage_metadata:
        print(f"User prompt: {user_interaction.prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(
            f"Response tokens: {response.usage_metadata.candidates_token_count}")
    if response.candidates:
        messages.extend([c.content for c in response.candidates if c.content])
    if response.function_calls is not None and len(response.function_calls) > 0:
        for function_call in response.function_calls:
            function_call_result = call_function(
                function_call, user_interaction.verbose)
            if function_call_result.parts is None or len(function_call_result.parts) == 0:
                raise RuntimeError(
                    f"Expected parts to have something, is: {function_call_result.parts}")
            messages.append(types.Content(
                role="user", parts=function_call_result.parts))
            res = function_call_result.parts[0].function_response
            if res is None:
                raise RuntimeError(f"Function_response is: {res}")
            res = res.response
            if res is None:
                raise RuntimeError(f"Function_response's response is: {res}")

            if user_interaction.verbose:
                print(f"-> {res}")

    else:
        print(response.text)
        return True
    return False


def main():

    user_interaction = build_user_interaction()
    messages = [
        types.Content(
            role="user",
            parts=[types.Part(text=user_interaction.prompt)]
        )
    ]

    for i in range(20):
        if ai_turn(messages, user_interaction, i):
            break
        time.sleep(15)
    else:
        print(f"Max i reached, messages: {[m.parts for m in messages]}")
        sys.exit(1)


if __name__ == "__main__":
    load_dotenv()
    main()
