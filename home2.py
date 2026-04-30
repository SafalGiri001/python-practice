while True:
    print("\n---NumberChecker---")



    a = int(input("enter a number: "))
    if a%2 == 0:
        print("the number is even")
    else:
        print("the number is odd")

    again = input("do you want to continue? (y/n): ")
    if again.lower() != "y":
        print("thank you")
        break
