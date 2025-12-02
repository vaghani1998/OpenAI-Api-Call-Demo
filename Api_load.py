from openai import OpenAI

client = OpenAI(api_key="OPENAI_API_KEY")

prompt = input("Ask anything: ")

response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

print("AI:", response.choices[0].message.content)
