#q1
SafalG_num = float(input("Enter a number: "))

if SafalG_num > 0:
    print("Positive")
elif SafalG_num < 0:
    print("Negative")
else:
    print("Zero")

#Q2
SafalG_score = float(input("Enter your score: "))

if SafalG_score >= 80:
    print("A")
elif SafalG_score >= 70:
    print("B")
elif SafalG_score >= 60:
    print("C")
elif SafalG_score >= 50:
    print("D")
else:
    print("F")


#q3
SafalG_age = int(input("Enter your age: "))

if SafalG_age < 12:
    SafalG_price = 5
elif SafalG_age <= 64:
    SafalG_price = 10
else:
    SafalG_price = 7

print(f"Ticket price: ${SafalG_price}")