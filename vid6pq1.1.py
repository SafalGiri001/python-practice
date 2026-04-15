#qns1
cities = ["kathmandu","damauli","pokhara","chitwan"]

def print_len(list):
    print(len(list))

print_len(cities)

#qns2
cities = ["kathmandu","damauli","pokhara","chitwan"]
heroes = ["thor","ironman","captain","hulk"]


def print_len(list):
    print(len(list))

def print_list(list):
    for item in list:
        print(item,end=" ")
print_list(cities)


#qns3


def cal_fact(n):
    fact = 1
    for i in range(1,n+1):
        fact *= i
    print(fact)
cal_fact(5)





