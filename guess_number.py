import random

def guess_number():
    """
    Simple number guessing game:
    - The program picks a random integer between 1 and 100.
    - The user guesses until they find the number or type 'q' to quit.
    - The program gives feedback ("Too low"/"Too high") and counts attempts.
    """
    number_to_guess = random.randint(1, 100)
    attempts = 0

    print("Welcome to Guess the Number!")
    print("I'm thinking of a number between 1 and 100.")
    print("Type 'q' at any time to quit.\n")

    while True:
        user_input = input("Enter your guess (1-100) or 'q' to quit: ").strip().lower()

        if user_input == 'q':
            print(f"You quit. The number was {number_to_guess}.")
            break

        try:
            user_guess = int(user_input)
        except ValueError:
            print("❌ Invalid input. Please enter an integer between 1 and 100 or 'q' to quit.")
            continue

        if not 1 <= user_guess <= 100:
            print("❌ Out of range. Please guess a number between 1 and 100.")
            continue

        attempts += 1

        if user_guess < number_to_guess:
            print("Too low! Try again.\n")
        elif user_guess > number_to_guess:
            print("Too high! Try again.\n")
        else:
            print(f"🎉 Congratulations! You've guessed the number {number_to_guess} in {attempts} attempt{'s' if attempts != 1 else ''}.")
            break

if __name__ == "__main__":
    try:
        guess_number()
    except KeyboardInterrupt:
        print("\nInterrupted. Goodbye!")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")
