#q1
SafalG_num = 10
while SafalG_num >= 1:
    print(SafalG_num)
    SafalG_num -= 1
print("Liftoff!")



#q2
SafalG_password = ""
while SafalG_password != "secret123":
    SafalG_password = input("Enter password: ")
print("Correct password!")




#q3
SafalG_number = 7
SafalG_guess = 0
while SafalG_guess != SafalG_number:
    SafalG_guess = int(input("Guess the number: "))
print("Correct! You guessed it!")