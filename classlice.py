count = 0
p_n= '+977+11'
f_r = ('')
for i in range(len(p_n)):
    if p_n[i] == '+':
        count += 1
        if count == 2:
            continue
    f_r += p_n[i]

print(f_r)