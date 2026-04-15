i = 0
while i <= 5:
    if (i ==3):
        i = i + 1
        continue
    print(i)
    i = i + 1




tup = (1,2,3,4,5,3,4)
x = 3
i = 0
while i<len(tup):
    if (tup[i] == x):
        print("found at idx", i)
    i = i + 1

