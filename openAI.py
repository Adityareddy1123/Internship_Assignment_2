from openai import OpenAI

client = OpenAI(api_key="OPENAI_API_KEY")

def ask_openai(prompt):
    try:
        res = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )
        return res.choices[0].message.content
    except Exception as e:
        return f"Error: {e}"
#creating a user input
user_input = input("Enter prompt: ")
print(ask_openai(user_input))