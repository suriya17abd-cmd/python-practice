import requests

API_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen2.5:0.5b-instruct"

print("WELCOME TO MY FIRST AI APPLICATION")
print("-" * 20)
user_prompt = input("\nask your ai:").strip()

if not user_prompt:
    print("please enter a message")
else:
    messages = [
        {
            "role": "system",
            "content": "You are an expert Agentic AI Developer. Teach me with practical Python examples."
        },
        {
            "role": "user",
            "content": user_prompt,
        },
    ]
    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "stream": False,
    }

    try:
        print("\nsending message to the ai....")
        response = requests.post(API_URL, json=payload, timeout=120)
        response.raise_for_status()
        data = response.json()
        answer = data["message"]["content"]
        print(answer)
        print("message successfully received")
        print("check http status:", response.status_code)

    except requests.exceptions.ConnectionError:
        print("check for an internet connection")
    except requests.exceptions.Timeout:
        print("request timed out")
        print("try again when your model is ready")
    except requests.exceptions.HTTPError:
        print("failed the api request")
        print("check the model name and api request")
        print("server response:", response.text)
    except requests.exceptions.RequestException as error:
        print("\nrequest failed:", error)


    
