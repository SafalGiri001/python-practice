list = [1,4,9,16,25,36,49,64,81,100]
for ind in list:
    print(ind)



list = [1,4,9,16,25,36,49,64,81,100]

x = 9
idx = 0
for el in list:
    if(el ==x):
        print("number found at idx", idx)
    idx = idx + 1