import os
from dotenv import load_dotenv
from ollama import Client
from ollama import chat
from ollama import ChatResponse


def main():
    client = Client(
        host=os.environ.get(
            "OLLAMA_HOST", "http://host.docker.internal:11434"),
        headers={'x-some-header': 'some-value'}
    )
    # models.generate_content
    # .text
    response: ChatResponse = client.chat(model='glm-4.7-flash', messages=[
        {
            'role': 'user',
            'content': '"Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."',
        },
    ])
    print(f"Prompt tokens: {response.prompt_eval_count}")
    print(f"Response tokens: {response.eval_count}")
    print(response['message']['content'])


if __name__ == "__main__":
    load_dotenv()
    main()
