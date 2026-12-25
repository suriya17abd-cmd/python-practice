def calcualtion(a,b):
    return a+b
def greeting(name):
    return "hello {name} mache eppadi irukka"
def study_time():
    return "redmind:plase practice python function"
tools={
    "calculate":calcualtion,
    "greeting":greeting,
    "study":study_time
}
def agent(tool_name,*arg):
    if not tool_name in tools:
        print("Error:tool not find")
    select_tool=tools[tool_name]
    result=select_tool(*arg)
    return result
print("\nAgent:Calculation")
print(agent("calculate",23,45))
print("\nAgent:greting")
print(agent("greeting","suriya"))
print("\nAgent:study_time")
print(agent("study"))