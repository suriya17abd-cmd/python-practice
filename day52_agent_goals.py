goal="help with python learn"
obesarvations={
    "variables":"complate",
    "conditions":"complate",
    "functions":"needed the pratice",
    "loops":"not study this"
}
def making_dicsion(obesarvations):
    if obesarvations["loops"]=="not study this":
        return "learn python loops"
    elif obesarvations["function"]=="needed the pratice":
        return "practice the function"
    else:
        return "revision for the python test"
def take_action(dicsion):
    if dicsion=="learn python loops":
        print("action:solve the 5 promble")
    elif dicsion=="practice the function":
        print("action:study pyhon function")
    else:
        print("action:action can be complate revision test")
print("agent goal:",goal)
print("\nobesarvision")
for topic,status in obesarvations.items():
    print(topic,":",status)
dicsion=making_dicsion(obesarvations)
print("\nAgent dicsion:",dicsion)
print("\nAgent action")
take_action(dicsion)

    