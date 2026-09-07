#q1
SafalG_num = int(input("Enter a number: "))
for SafalG_i in range(1, 11):
    print(SafalG_num * SafalG_i)


#q2
SafalG_names = ["Ram", "Shyam", "Hari", "Sita", "Gita"]
for SafalG_position, SafalG_name in enumerate(SafalG_names):
    print(SafalG_position, SafalG_name)


#q3
SafalG_sum = 0
for SafalG_num in range(2, 51, 2):
    SafalG_sum += SafalG_num
print(SafalG_sum)