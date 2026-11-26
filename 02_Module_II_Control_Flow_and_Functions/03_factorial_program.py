def factorial_for_loop(number):
    result = 1
    for i in range(1, number + 1):
        result *= i
    return result


def factorial_while_loop(number):
    result = 1
    counter = number
    while counter > 1:
        result *= counter
        counter -= 1
    return result


def display_batch_factorials(*numbers):
    print("\nBatch Factorial Calculation:")
    for index, val in enumerate(numbers, start=1):
        if val < 0:
            print(f"Item {index}: {val}! is undefined for negative integers.")
        else:
            print(f"Item {index}: {val}! = {factorial_for_loop(val)}")


num = int(input("Enter a non-negative integer to find its factorial: "))

if num < 0:
    print("Factorial is not defined for negative numbers.")
elif num == 0:
    print("0! = 1")
else:
    res_for = factorial_for_loop(num)
    res_while = factorial_while_loop(num)
    print(f"Factorial of {num} using for loop   : {res_for}")
    print(f"Factorial of {num} using while loop : {res_while}")

first_val = int(input("Enter first number for batch factorial: "))
second_val = int(input("Enter second number for batch factorial: "))
third_val = int(input("Enter third number for batch factorial: "))

display_batch_factorials(first_val, second_val, third_val)
