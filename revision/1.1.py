#q1
a = int (input("enter first number: "))
b = int(input("enter second number: "))
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a**b)
print(a//b)
print(a%b)


#q2
number = int(input ("enter a number: "))
if number%2 == 0:
    print("the given number is even")
else:
    print("the number is odd ")

#q3
bill = float (input("Enter the bill amount: "))
tip_percentage = float (input ("enter the tip percentage: "))
tip = bill*(tip_percentage/100)
total = bill + tip
print(tip)
print(total)