import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

# Load environment variables
load_dotenv()

# Get API key from .env
API_KEY = os.getenv("HF_API_KEY")

# Create client with secure key
client = InferenceClient(token=API_KEY)

# take input from user
prompt = input("Enter prompt: ")

try:
    response = client.chat_completion(
        messages=[
            {"role": "user", "content": prompt}
        ],
        model="meta-llama/Meta-Llama-3-8B-Instruct"
    )

    print(response.choices[0].message.content)

except Exception as e:
    print("Error:", e)