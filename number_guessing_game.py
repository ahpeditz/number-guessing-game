import random
def main():
    secret_number = random.randint(1, 100)
    print("Welcome to the Number Guessing Game!")
    user_input = int(input("Guess a number between 1 and 100: "))
    attempts = 1
    while user_input != secret_number:
        if user_input < secret_number:
            print("Too low!")
        elif user_input > secret_number:
            print("Too high!")
        attempts += 1
        user_input = int(input("Guess a number between 1 and 100: "))

    print("Congratulations! You guessed the number!")
    print(f"It took you {attempts} attempts to guess the number.")
    play_again = input("Do you want to play again? (y/n) ")
    if play_again == "y":
        main()


if __name__ == "__main__":
    main()