def build_prompt(Task,context,audience,constraints,output_format):
    prompt=f"""
TASK:
{Task}
CONTEXT:
{context}
AUDIENCE:
{audience}
CONSTRAINTS:
{constraints}
OUTPUT_FORMAT:
{output_format}
"""
    return prompt
print("welcome to ai prompt builder")
print(30*"-")
Task=input("what should ai do?")
context=input("give the same context:")
audience=input("who is the audience?")
constraints=input("what instructions should ai follow?")
output_format=input("expected output format")
if not Task.strip():
    print("task is the empty")
else:
    result=build_prompt(Task,context,audience,constraints,output_format)
print("you generated ai prompt")
print(30*"-")
print(result)
print("prompt create successfully")
    
