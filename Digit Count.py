print("******************************************************************************************************************************************")
print("Number Digits count")
print("******************************************************************************************************************************************")

string = input("Enter a number : ")

# Create a set of digits in the number to avoid repeating the same digit
digits_seen = set()

for digit in string:
    if digit.isdigit() and digit not in digits_seen:
        count = string.count(digit)
        print(f"{digit} has occurred in your number {count} times")
        digits_seen.add(digit)
