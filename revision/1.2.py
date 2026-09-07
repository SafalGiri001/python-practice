name = input("enter your name : ")
age = int(input("enter your age: "))
print(f'Hello {name}, you are {age} year old')

#q2
C = float(input("enter the temperature in Celsius: "))
F = C * 9/5 + 32
print(f'{F:.1f}')


#q3
item1 = input("enter the name of item1: ")
item2 = input("enter the name of item2")
item3 = input("enter the name of item3")
price1 = float(input("enter the price of item1: "))
price2 = float (input("enter the price of item2"))
price3 = float (input("enter the price of item3"))
total = price1 + price2 + price3
print(f'{item1}: {price1}')
print(f'{item2}: {price2}')
print(f'{item3}: {price3}')
print(total)
