#Number Guessing Game
# creating a number guessing game
import random

best_score = None
play_again = "yes"

while play_again == "yes":

    number = random.randint(1,100)
    attempts = 7
    used_attempts = 0

    print("Guess the number between 1 and 100")

    while attempts > 0:
        guess = int(input("enter your guess: "))
        used_attempts += 1
        attempts -= 1

        if guess == number:
            print("Congratulations! you guessed the number")
            print("Attempts used:",used_attempts)

            if best_score == None or used_attempts < best_score:
                best_score = used_attempts
                print("Best score is:",best_score)
            break

        elif guess > number:
            print("Too High")
        else:
            print("Too Low")

        if abs(guess - number) <= 5:
            print("Hint: you are very close")

        print("Attempts remaining:",attempts)

    if attempts == 0 and guess != number:
        print("You failed! The number was:",number)

    play_again = input("Do you want to play again? (yes/no): ")

print("Game Over")