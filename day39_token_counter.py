import tiktoken
encoding=tiktoken.get_encoding("cl100k_base")
print("welcome to token counter")
text=input("\nenter text:")
tokens=encoding.encode(text)
token_count=len(tokens)
print("\norignal text:")
print(text)
print("\ntoken IDs: ")
print(tokens)
print("\ntotal token:")
print(token_count)
decoding=encoding.decode(tokens)
print("\ndecoding text:")
print(decoding)
context_window=50
reserved_tokens=10
available_tokens=context_window-reserved_tokens
print("\ncontext window :",context_window)
print("\navailble tokens:")
print(available_tokens)
if token_count<=available_tokens:
    print("status: text is within the context window limit")
else:
    print("status: text exceeds the context window limit")