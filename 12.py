s = input()
m = s.split()
a = int(m[0])
sign = m[1]
b = int(m[2])
if sign == '+':
    print(a + b)
elif sign == '-':
    print(a - b)
elif sign == '*':
    print(a * b)
elif sign == '/':
    print(a / b)

