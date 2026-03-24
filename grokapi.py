import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get API key from .env file
API_KEY = os.getenv("GROQ_API_KEY")

URL = "https://api.groq.com/openai/v1/chat/completions"

def ask_ai(prompt):
    try:
        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }

        data = {
            "model": "llama-3.1-8b-instant",
            "messages": [{"role": "user", "content": prompt}]
        }

        res = requests.post(URL, headers=headers, json=data)
        response = res.json()

        if "choices" in response:
            return response["choices"][0]["message"]["content"]
        else:
            return f"Error: {response}"

    except Exception as e:
        return f"Error: {e}"


# take input from user
user_input = input("Enter prompt: ")
print(ask_ai(user_input))