import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com")


def main():
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": "你是一个有帮助的助手。"},
            {"role": "user", "content": "Who are you？"}
        ],
        n=1,
    )

    content = response.choices[0].message.content
    print(content)


if __name__ == "__main__":
    print("Hello, OpenAI API!")
    main()
