import random

def number_guessing_game():
    number = random.randint(1, 100)
    attempts = 5
    for _ in range(attempts):
        try:
            guess = int(input("Guess the number (1-100): "))
            if guess == number:
                print("Congratulations! You guessed the number!")
                return
            elif guess < number:
                print("Too low!")
            else:
                print("Too high!")
        except ValueError:
            print("Please enter a valid number.")
    print(f"Sorry, you're out of attempts. The number was {number}.")

number_guessing_game()