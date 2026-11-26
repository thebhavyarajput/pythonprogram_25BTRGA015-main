import math

first_number = float(input("Enter first number: "))
second_number = float(input("Enter second non-zero number: "))

addition = first_number + second_number
subtraction = first_number - second_number
multiplication = first_number * second_number
division = first_number / second_number
floor_division = first_number // second_number
modulus = first_number % second_number
power_result = math.pow(first_number, second_number)
sqrt_first = math.sqrt(math.fabs(first_number))
sqrt_second = math.sqrt(math.fabs(second_number))

print("\n--- Simple Calculator Results ---")
print(f"Addition       : {first_number} + {second_number} = {addition:.4f}")
print(f"Subtraction    : {first_number} - {second_number} = {subtraction:.4f}")
print(f"Multiplication : {first_number} * {second_number} = {multiplication:.4f}")
print(f"Division       : {first_number} / {second_number} = {division:.4f}")
print("Floor Division : {} // {} = {}".format(first_number, second_number, floor_division))
print("Modulus        : {} % {} = {:.4f}".format(first_number, second_number, modulus))
print("Power          : {} ^ {} = {:.4f}".format(first_number, second_number, power_result))
print(f"Square Root of |{first_number}|  = {sqrt_first:.4f}")
print(f"Square Root of |{second_number}| = {sqrt_second:.4f}")
