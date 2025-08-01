a = int(input("First Number:"))
b = int(input("Second Number:"))
x = input("Operation(+, /, -, *):")

if x == "+": print(f"{a} + {b} = {a + b}")
elif x == "/": print(f"{a} / {b} = {a / b}")
elif x == "-": print(f"{a} - {b} = {a - b}")
elif x == "*": print(f"{a} * {b} = {a * b}")
else: print("Invalid Operation")
