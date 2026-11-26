import random


def get_hint(guess, target):
    difference = abs(guess - target)
    if guess < target:
        if difference <= 5:
            return "Slightly low, very close!"
        else:
            return "Too low!"
    else:
        if difference <= 5:
            return "Slightly high, very close!"
        else:
            return "Too high!"


def play_guessing_game(lower_bound=1, upper_bound=50, max_attempts=7):
    secret_number = random.randint(lower_bound, upper_bound)
    attempts_used = 0
    won = False

    print(f"\nGuess the secret number between {lower_bound} and {upper_bound}.")
    print(f"Maximum attempts allowed: {max_attempts}")

    while attempts_used < max_attempts:
        guess = int(input(f"Attempt {attempts_used + 1}/{max_attempts} - Enter guess: "))

        if guess < lower_bound or guess > upper_bound:
            print(f"Out of bounds! Please enter a value from {lower_bound} to {upper_bound}.")
            continue

        attempts_used += 1

        if guess == secret_number:
            won = True
            break
        else:
            print(get_hint(guess, secret_number))

    if won:
        score_calc = lambda remaining: (remaining + 1) * 10
        points = score_calc(max_attempts - attempts_used)
        print(f"\nCorrect! You guessed {secret_number} in {attempts_used} attempt(s). Score: {points}")
    else:
        print(f"\nOut of attempts! The secret number was {secret_number}.")


lower = int(input("Enter lower bound (e.g., 1): "))
upper = int(input("Enter upper bound (e.g., 20): "))
attempts = int(input("Enter max attempts (e.g., 5): "))

if lower >= upper or attempts <= 0:
    print("Invalid custom settings. Starting with default range 1 to 50 and 7 attempts.")
    play_guessing_game()
else:
    play_guessing_game(lower_bound=lower, upper_bound=upper, max_attempts=attempts)
