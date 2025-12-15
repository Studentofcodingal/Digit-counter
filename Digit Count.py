print("******************************************************************************************************************************************")
print("Number Digits count")
print("******************************************************************************************************************************************")

string = input("Enter a number : ")
fig = input("Enter a single digit from your number : ")
i = 0
count = 0
while(i < len(string)):
    if(string[i] == fig):
        count = count + 1
    i = i + 1
if count == 0:
    print("This digit does not exist in your word")
else:
    print(fig, "has occured in your number", count , "times")