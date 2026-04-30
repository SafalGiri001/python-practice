import random
number = random.randint(1,100)
attempts = 0
while True:
    try:
        guess = int(input("enter your guess: "))
    except:
        print("enter a valid number")
        continue
    attempts +=1
    if guess ==  number:
        print("you guessed right")
        break
    elif guess > number:
        print("your guess is too high")
    else:
        print("your guess is too low")
