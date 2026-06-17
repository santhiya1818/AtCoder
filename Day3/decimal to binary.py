user_input = input("Enter a decimal number: ")
if not user_input.isdigit() or int(user_input) <= 0:
    print("Invalid input")
else:
    decimal = int(user_input)
    binary_string = bin(decimal)[2:]
    count_ones = binary_string.count('1')
    print(f"Binary representation: {binary_string}")
    print(f"Count of 1's: {count_ones}")

