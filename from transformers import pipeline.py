from transformers import pipeline
generator=pipeline("text2text-generation",model="google/flan-t5-small")
print("welcome to ai assisant")
prompt=input("enter the prompt:")
result=generator(prompt,max_new_tokens=120)
print("\nAI generate text:")
print(result[0]["generated_text"])