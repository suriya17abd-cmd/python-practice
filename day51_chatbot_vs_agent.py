print("1.simple chatbox")
print("2.simple ai agent")
choice=int(input("choice the 1 and 2:"))
if choice==1:
    print("simple chatbox")
    message=input("you:").lower()
    if "hello" in message:
        print("bot:hello how are you?")
    elif "python" in message:
        print("bot:python is a programming language")
    else:
        print("bot:i don't understand this quetion")
elif choice==2:
    print("simple ai agent")
    goal=input("enter you goal:").lower()
    if "calculate" in goal:
        print("ai agent will be used in calculation")
        a=float(input("enter the number"))
        b=float(input("enter the number"))
        result=a+b
        print("ai agent:calculation complate")
        print("result:",result)
    elif "greet" in goal:
        print("ai agent will be used in greet")
        print("Hello!,Welcome!")
    else:
        print("i don't complate the task")
else:
    print("invaild choice")



