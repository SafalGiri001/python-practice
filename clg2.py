#escape character

print('name\tage\tsalaries')
print('ram\t13\t4')


print('ok'*12)

print('I\'ll')


print('hello\rram') #back character(ram) overtake front characters(hel)and lo remains as it is

stamp='2026-11-12'
a = stamp.split('-')
print(a)

print(stamp[ : ])
print(stamp[0 : 3])
print(stamp[3:])
print(stamp[:-2])
print(stamp[-2:])
print(stamp[ :-2:-1])
print(stamp[ :-2:-3])
print(stamp[-4:3:8])

#if we write more than the numbers (19) the system will get answer up to the number present (9)
print(stamp[ : :0]) #error