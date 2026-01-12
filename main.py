with open("currency.txt") as f:
    lines = f.readlines()
currDict={}
for line in lines:
    parsed = line.split("\t")
    currDict[parsed[0]] =parsed[1]

amount = int(input("Enter Amount: "))
print("Enter the name of currency of you want to convert\n Available Optiions")
[print(items) for items in currDict.keys()]
currency = input("Please Enter One of these  Currency: ")
print(f"{amount} INR is Equal to {amount*float(currDict[currency])} {currency}")