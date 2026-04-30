import random
secret = random.randint(1, 100)
print("guess a number between 1 and 100")

while True:
    guess = int(input("guess a number: "))
    if guess == secret:
        print("you guessed right")
        break
    elif guess <secret:
        print("you guessed too low")
    else:
        print("you guessed too high")