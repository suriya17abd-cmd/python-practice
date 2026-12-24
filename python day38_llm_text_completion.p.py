from transformers import pipeline
nime=pipeline("text-generation",model="distilbert/distilgpt2")
def post(prompt):
    result=nime(prompt,max_new_tokens=80,do_sample=False,pad_token_id=nime.tokenizer.eos_token_id)
    return result[0],["generated_text"]
prompt = "Artificial intelligence can"
prompts = [prompt]
for prompt in prompts:
    print("prompt:", prompt)
    print("output:", post(prompt))