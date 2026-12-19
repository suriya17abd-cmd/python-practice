import requests
API_URL="http://localhost:11434/api/chat"
MODEL_NAME="qwen2.5:0.5b-instruct"
def calculate(operation,a,b):
    if (
        isinstance(a,bool)
        or isinstance(b,bool)
        or not isinstance(a,(int,float))
        or not isinstance(b,(int,float))
    ):
        raise ValueError("Arguments must be number")
    if operation=="add":
        return a+b
    elif operation=="subtract":
        return a-b
    elif operation=="multiply":
        return a*b
    elif operation=="divide":
        if b==0:
            raise ValueError("cannot divide by 0")
        return a/b
    else:
        raise ValueError("unkown operation")
tools=[
    {
        "type":"function",
        "function":{
            "name":"calculate",
            "description":"calculate two numbers using addition,subtraction,multiplication or divide",
            "parameters":{
                "type":"object",
                "properties":{
                    "operation":{
                        "type":"string",
                        "enum":[
                            "add",
                            "subtract",
                            "multiply",
                            "divide"
                        ]
                    },
                    "a":{
                        "type":"number"
                    },
                    "b":{
                        "type":"number"
                    }
                },
                "required":[
                    "operation",
                    "a",
                    "b"
                ]
            }       
            
        }
    }
]
print("WELCOME TO THE MY AI CALCULATER..")
print(20*"-")
user_prompt=input("ask you question:").strip()
if not user_prompt:
    print("plase enter prompt.")
else:
    message=[
        {
            "role":"system",
            "content":(
                "you are useful maths assistant."
                "for mathematical calculations,always"
                "use the calculate tool.do not calculate"
                "the result yourself.Explain the result"
                "after receiving the tools response."
            )
        },
        {
            "role":"user",
            "content":user_prompt
        }
    ]
    try:
        print("\nai check the question..")
        payload={
            "model":MODEL_NAME,
            "messages":message,
            "tools":tools,
            "stream":False
        }
        response=requests.post(API_URL,json=payload,timeout=180)
        response.raise_for_status()
        data=response.json()
        assistant_message=data["message"]
        message.append(assistant_message)
        tool_calls=assistant_message.get("tool_calls",[])
        if not tool_calls:
            print("\n no structed tool call received")
            print("AI response:",assistant_message.get("content",""))
        else:
            for call in tool_calls:
                function=call["function"]
                function_name=function["name"]
                arguments=function["arguments"]
                print("tool call received..")
                print(20*"-")
                print("function:",function_name)
                print("arguments:",arguments)
                if function_name=="calculate":
                    try:
                        result=calculate(**arguments)
                    except(ValueError,TypeError)as error:
                        result=f"calculate error:{error}"
                else:
                    result="unkowm tools required"
                print("python tool result:",result)
                message.append({
                    "role":"tool",
                    "tool_name":function_name,
                    "content":str(result)

                }
                )
            print("\n ai generate final result..")
            final_payload={
                "model":MODEL_NAME,
                "message":message,
                "stream":False
            }
            final_response=requests.post(API_URL,json=final_payload,timeout=180)
            final_response.raise_for_status()
            final_data=final_response.json()
            print("FINAL AI AWSER..")
            print(20*"-")
            print(final_data["message"]["content"])
    except requests.exceptions.ConnectionError:
        print("conncetion error")
        print("plase start ollama")
    except requests.exceptions.Timeout:
        print("\nrequests timeout")
    except requests.exceptions.HTTPError:
        print("HTTP error")
        print(response.text)
    except (KeyError,ValueError)as Error:
        print("\n response processing error",error)
    except requests.exceptions.RequestException:
        print("\nrequests faild error:",error)