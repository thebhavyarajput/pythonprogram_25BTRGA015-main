student_name = input("Enter student name: ")
student_age = int(input("Enter student age: "))
student_cgpa = float(input("Enter current CGPA: "))
credits_completed = int(input("Enter completed credits: "))
first_num = int(input("Enter first integer: "))
second_num = int(input("Enter second integer: "))

is_eligible = credits_completed >= 20

print(f"\nStudent Profile: Name = {student_name}, Age = {student_age}, CGPA = {student_cgpa:.2f}")
print("Credits Completed: {}, Eligible: {}".format(credits_completed, is_eligible))

print("\nData Types and Memory Identifiers:")
print(f"student_name -> value: {student_name}, type: {type(student_name)}, id: {id(student_name)}")
print(f"student_age -> value: {student_age}, type: {type(student_age)}, id: {id(student_age)}")
print(f"student_cgpa -> value: {student_cgpa}, type: {type(student_cgpa)}, id: {id(student_cgpa)}")
print(f"is_eligible -> value: {is_eligible}, type: {type(is_eligible)}, id: {id(is_eligible)}")

age_as_float = float(student_age)
cgpa_as_int = int(student_cgpa)
age_as_string = str(student_age)
credits_as_bool = bool(credits_completed)

print("\nType Casting Results:")
print("Float age: {}, Integer CGPA: {}, String age: '{}', Boolean credits: {}".format(
    age_as_float, cgpa_as_int, age_as_string, credits_as_bool
))

print("\nArithmetic Operators:")
print(f"{first_num} + {second_num} = {first_num + second_num}")
print(f"{first_num} - {second_num} = {first_num - second_num}")
print(f"{first_num} * {second_num} = {first_num * second_num}")
print(f"{first_num} / {second_num} = {first_num / second_num:.4f}")
print(f"{first_num} // {second_num} = {first_num // second_num}")
print(f"{first_num} % {second_num} = {first_num % second_num}")
print(f"{first_num} ** {second_num} = {first_num ** second_num}")

print("\nRelational Operators:")
print(f"{first_num} == {second_num} : {first_num == second_num}")
print(f"{first_num} != {second_num} : {first_num != second_num}")
print(f"{first_num} > {second_num}  : {first_num > second_num}")
print(f"{first_num} < {second_num}  : {first_num < second_num}")
print(f"{first_num} >= {second_num} : {first_num >= second_num}")
print(f"{first_num} <= {second_num} : {first_num <= second_num}")

cond_one = first_num > 0
cond_two = second_num > 0
print("\nLogical Operators:")
print(f"{cond_one} and {cond_two} : {cond_one and cond_two}")
print(f"{cond_one} or {cond_two}  : {cond_one or cond_two}")
print(f"not {cond_one}          : {not cond_one}")

running_value = first_num
print("\nAssignment Operators:")
print(f"Initial value  : {running_value}")
running_value += second_num
print(f"After += {second_num}    : {running_value}")
running_value -= second_num
print(f"After -= {second_num}    : {running_value}")
running_value *= second_num
print(f"After *= {second_num}    : {running_value}")

print("\nBitwise Operators:")
print(f"{first_num} & {second_num}  = {first_num & second_num}")
print(f"{first_num} | {second_num}  = {first_num | second_num}")
print(f"{first_num} ^ {second_num}  = {first_num ^ second_num}")
print(f"~{first_num}      = {~first_num}")
print(f"{first_num} << 1   = {first_num << 1}")
print(f"{first_num} >> 1   = {first_num >> 1}")
