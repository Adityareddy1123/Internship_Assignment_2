import requests

URL = "http://localhost:11434/api/generate"

def ask_ollama(prompt):
    try:
        data = {
            "model": "llama3",   
            "prompt": prompt,
            "stream": False
        }

        res = requests.post(URL, json=data)
        response = res.json()

        if "response" in response:
            return response["response"]
        else:
            return f"Error: {response}"

    except Exception as e:
        return f"Error: {e}"


user_input = input("Enter prompt: ")
print(ask_ollama(user_input))