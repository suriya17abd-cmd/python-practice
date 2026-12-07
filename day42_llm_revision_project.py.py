import json
SYSYTEM_PROMPT="""
you are a beginner-frindly python teacher.,
explain in simple english.,
give practical examples."""
def one_messages(user_prompt):
    massages=[
    {
        "role":"user",
        "content":user_prompt
    },
    {
        "role":"system",
        "content":SYSYTEM_PROMPT.strip()
    }
    ]
    return massages
def check_context_buget(messages):
    total_words=sum(len(message["content"].strip())
    for message in messages)
    context_limit=100
    print("\ncontext check")
    print(20*"-")
    print("total words in context:",total_words)
    print("context limit:",context_limit)
    if total_words<=context_limit:
        print("status:within limit.")
    else:
        print("status:exceed limit.")
print("WELCOME TO LLM REVISEN")
print(20*"-")
user_prompt=input("enter the question: ")
if not user_prompt.strip():
    print("error:empty prompt.")
else:
    messages=one_messages(user_prompt)
    print("STRUCTURED MESSAGES")
    print(20*"-")
    print(json.dumps(messages,indent=4))
    check_context_buget(messages)
    print("LLM request is complete.")

