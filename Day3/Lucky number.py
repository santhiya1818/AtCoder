car_input = input("Enter the car no:")
if not car_input.isdigit() or len(car_input) != 4 or int(car_input) <= 0:
    print(f"{car_input} is not a valid car number")
else:
    car_number = int(car_input)
    digit_sum = 0
    temp = car_number
    while temp > 0:
        digit_sum += temp % 10
        temp //= 10
    if digit_sum % 3 == 0 or digit_sum % 5 == 0 or digit_sum % 7 == 0:
        print("Lucky Number")
    else:
        print("Sorry its not my lucky number")

