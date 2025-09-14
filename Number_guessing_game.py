import random

life = 0
guessing_number = True


def life_counter():
    global life
    global guessing_number
    life -= 1
    if life == 0:
        print("You've run out of guesses, you lose.")
        guessing_number = False
    else:
        print("Guess again!")
        print(f"You have {life} attempts remaining to guess the number.")


print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")
number = random.randint(1,100)
game_level = input("Choose a difficulty. Type 'easy' or 'hard': ")

if game_level == "easy":
    life = 10
else:
    life = 5

print(f"You have {life} attempts remaining to guess the number.")


while guessing_number:
    guess = int(input("Make a guess: "))
    if guess == number:
        print(f"You got it! The Answer was {number}.")
        guessing_number = False
    elif guess > number:
        print("Too high.")
        life_counter()
    elif guess < number:
        print("Too low.")
        life_counter()



