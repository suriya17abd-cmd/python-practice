print("MY FIRST AI AGENT")
print("-"*10)
goal=input("what do you want?").lower()
if "calculate" in goal:
    print("Agent decision:use calculator tool")
    number1=float(input("enter the first number"))
    number2=float(input("enter the second number"))
    operator=input("enter +,-,*,/:")
    def result(number1,number2,operator):
        if operator=="+":
            return number1+number2
        elif operator=="-":
            return number1-number2
        elif operator=="*":
            return number1*number2
        elif operator=="/":
            if number2==0:
                raise ValueError("can't divide in zero")
            return number1/number2
        else:
            print("unknow in operator")
    print("Agent action:calculate")
    anwer=result(number1,number2,operator)
    print("result:",anwer)
elif "greet" in goal:
    print("Agent decision:use the greet tool")
    print("Hello welcome to the my AI assitance")
else:
    print("Agent decision:I don't know this task yet.")
    print("plase try calculate or greet.")
print("Agent task completed!")
