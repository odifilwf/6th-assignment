a = input()

def registers(a):
    for c in a:
        if c.islower():
            print(c.upper(), end="")
        if c.isupper():
            print(c.lower(), end="")
registers(a)
