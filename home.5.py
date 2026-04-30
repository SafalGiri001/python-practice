while True:
    print("1. 2+2+?")
    print("1) 1")
    print("2) 2")
    print("3) 3")
    print("4) 4")

    try:
        ans = input("enter your choice: ")
    except:
        print("invalid input so try again")
        continue
    if ans == "1":
        print("you guessed wrong")
    elif ans == "2":
        print("you guessed wrong")
    elif ans == "3":
        print("you guessed wrong")
    else:
        print("you guessed right")
        break