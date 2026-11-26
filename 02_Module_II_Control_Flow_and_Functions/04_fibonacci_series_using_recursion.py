def fibonacci_recursive(position):
    if position <= 0:
        return 0
    elif position == 1:
        return 1
    else:
        return fibonacci_recursive(position - 1) + fibonacci_recursive(position - 2)


def generate_fibonacci_series(total_terms):
    series_sum = 0
    print(f"\nFibonacci Series ({total_terms} terms):")
    for index in range(total_terms):
        term_value = fibonacci_recursive(index)
        series_sum += term_value
        print(f"Term {index + 1}: {term_value}")
    return series_sum


terms = int(input("Enter the number of terms for the Fibonacci series: "))

if terms <= 0:
    print("Please enter a positive integer greater than zero.")
else:
    total = generate_fibonacci_series(terms)
    nth_value = fibonacci_recursive(terms - 1)
    print(f"\nTerm at position {terms}: {nth_value}")
    print(f"Sum of first {terms} Fibonacci terms: {total}")
