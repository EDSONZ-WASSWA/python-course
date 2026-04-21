import random


def get_valid_guess(low, high):
    while True:
        user_input = input(f"Enter a number between {low} and {high}: ").strip()
        try:
            guess = int(user_input)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if guess < low or guess > high:
            print(f"Out of range. Please enter a number between {low} and {high}.")
            continue

        return guess


def play_round(round_number, low, high, max_attempts):
    secret = random.randint(low, high)
    attempts_used = 0

    print("\n" + "=" * 30)
    print(f"Round {round_number}")
    print(f"I'm thinking of a number from {low} to {high}.")
    print(f"You have {max_attempts} attempts.")

    while attempts_used < max_attempts:
        guess = get_valid_guess(low, high)  # invalid input doesn't use attempts
        attempts_used += 1

        if guess < secret:
            print("Too low")
        elif guess > secret:
            print("Too high")
        else:
            print(f"Correct! You guessed it in {attempts_used} attempt(s).")
            return True

    print(f"Game Over. The correct number was {secret}.")
    return False


def main():
    low = 1
    high = 100
    max_attempts = 7

    round_number = 1
    range_increase = 50  # bonus: range gets harder each round

    while True:
        play_round(round_number, low, high, max_attempts)

        play_again = input("\nPlay again? (y/n): ").strip().lower()
        if play_again != "y":
            print("Thanks for playing!")
            break

        round_number += 1
        high += range_increase


if __name__ == "__main__":
    main()
