import math


def is_prime(number):
    if number <= 1:
        return False
    elif number == 2:
        return True
    elif number % 2 == 0:
        return False
    else:
        limit = int(math.sqrt(number)) + 1
        for divisor in range(3, limit, 2):
            if number % divisor == 0:
                return False
        return True


def display_primes_in_range(start_val, end_val):
    print(f"\nPrime numbers between {start_val} and {end_val}:")
    prime_count = 0
    for candidate in range(start_val, end_val + 1):
        if not is_prime(candidate):
            continue
        prime_count += 1
        print(f"Prime {prime_count}: {candidate}")
    if prime_count == 0:
        print("No prime numbers found in the given range.")
    return prime_count


target_number = int(input("Enter an integer to check for primality: "))
parity = (lambda x: "Even" if x % 2 == 0 else "Odd")(target_number)

if is_prime(target_number):
    print(f"{target_number} ({parity}) is a Prime Number.")
else:
    print(f"{target_number} ({parity}) is NOT a Prime Number.")

range_start = int(input("Enter start of range: "))
range_end = int(input("Enter end of range: "))

if range_start > range_end:
    range_start, range_end = range_end, range_start

total_found = display_primes_in_range(range_start, range_end)
print(f"Total prime numbers found: {total_found}")
