# q1
SafalG_username = input("Enter your username: ")
SafalG_password = input("Enter your password: ")

if SafalG_username == "nexus" and SafalG_password == "rtt@123":
    print("Access Granted")
else:
    print("Login failed")


# q2
SafalG_num = int(input("Enter a number: "))

if SafalG_num >= 1 and SafalG_num <= 100:
    print("The number lies between 1 and 100")
else:
    print("It does not")


# q3
SafalG_year = int(input("Enter a year: "))

if (SafalG_year % 4 == 0 and SafalG_year % 100 != 0) or SafalG_year % 400 == 0:
    print("It is a leap year")
else:
    print("It is not a leap year")