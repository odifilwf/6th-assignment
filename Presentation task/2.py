a = input()

def digits_in (a):
    s = 0
    for c in a:
        if c.isdigit():
            s += 1
    return s
print(digits_in(a))