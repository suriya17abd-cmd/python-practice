import json
SYSTEM_PROMPT = """
you are a beginner-friendly  python teacher.
Explain everything in simple english.
give partical example"""
def one_message(user_prompt):
    if not user_prompt.strip():
        return None
    messages = [
        {"role": "system",
         "content": SYSTEM_PROMPT
         },
        {"role": "user",
         "content": user_prompt}
    ]
    return messages
print("welcome to chat message builder")
print(20*"-")
user_prompt=input("enter your question:")
messages=one_message(user_prompt)
if messages is None:
    print("no enter the question")
else:
    print("\nCHAT MESSAGES:")
    print(json.dumps(messages,indent=4))
    print(" messages created successfully")



