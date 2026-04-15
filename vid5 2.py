#qns 3
n = (input("enter a number"))
i = 1
while i <= 10:
    print(n*i)
    i = i + 1

#qns4
num = [1,4,9,16,25,36,49,64,100]
idx = 0
while idx < len(num):
    print(num[idx]) #num[0] num[1], num[2]..., num[9].
    idx = idx + 1


#qns5
tup = (1,4,9,16,25,36,49,64,100)
x = 9
idx = 0
while idx < len(tup):
    if (tup[idx] ==x):
        print(idx)
    else:
        print("finding..")
    idx = idx + 1









