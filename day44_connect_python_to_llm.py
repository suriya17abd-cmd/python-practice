import requests
URL_API="http://localhost:11434/api/tags"
print("WELCOME TO PYTHON + LLM CONNECTION")
print(20*"_")
try:
    response=requests.get(URL_API,timeout=5)
    response.raise_for_status()
    data=response.json()
    models=data.get("models",[])
    print("check response status:",response.status_code)
    print(len(models))
    if models:
        print("models inistalled")
        for model in models:
            print("_",model.get("name","unknown"))
    else:
        print("no models installled")
        print("download a model using ollama")
        
except requests.exceptions.ConnectionError:
    print("Connection error: Could not connect to the API. Please ensure the server is running.")
except requests.exceptions.HTTPError as error:
    print("HTTP error:",error)
except requests.exceptions.timeout:
    print("connection timeout")
except requests.exceptions.RequestException as error:
    print("An error occurred:",error)
except valueError:
    print("invaild json response from ollama ")