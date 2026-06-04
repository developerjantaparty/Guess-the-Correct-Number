import random
import time

# Level 1: guess a number between 1 and 10
random_number = random.randint(1, 10)
for attempt in range(3):
    guess = int(input("Guess the number between 1 and 10: "))
    print("Your guess is:", guess)
    if guess == random_number:
        print("Congratulations! You guessed the number.")
        time.sleep(2)
        break
    elif guess < random_number:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")
else:
    print("The correct number was:", random_number)
    exit()

# Level 2: guess a number between 1 and 20
print("Level 2")
random_number2 = random.randint(1, 20)
for attempt in range(3):
    guess = int(input("Guess the number between 1 and 20: "))
    print("Your guess is:", guess)
    if guess == random_number2:
        print("Congratulations! You guessed the number.")
        time.sleep(2)
        break
    elif guess < random_number2:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")
else:
    print("The correct number was:", random_number2)
    exit()

# Level 3: guess a number between 1 and 50
print("Level 3")
random_number3 = random.randint(1, 50)
for attempt in range(3):
    guess = int(input("Guess the number between 1 and 50: "))
    print("Your guess is:", guess)
    if guess == random_number3:
        print("Congratulations! You guessed the number.")
        print("You win!")
        break
    elif guess < random_number3:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")
else:
    print("The correct number was:", random_number3)