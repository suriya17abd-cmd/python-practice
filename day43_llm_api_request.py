import json
BASE_URL="http://localhost:11434"
ENDPOINT=BASE_URL+"/api/chat/"
model_name=input("enter the model name:").strip()
user_prompt=input("enter the prompt:").strip()
if not model_name or not user_prompt:
    print("error:model name and prompt cannot be empty")
else:
    payload={
        "model":model_name,
        "messages":[
            {
                "role":"system",
                "content":"you are a helpful assistant."  
            },
            {
                "role":"user",
                "content":user_prompt
            }
        ],
        "stream":False
    }
    headers={
        "Content-Type":"application/json"
    }
    print("\nLLM API request")
    print("endpoint",ENDPOINT)
    print("payload",json.dumps(payload,indent=4))
    print("headers",json.dumps(headers,indent=4))
    print("\n requests preparation successful")
    print("no api requests was sent yet.")

