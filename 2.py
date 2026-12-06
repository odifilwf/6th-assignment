a = input()
vowels = "aeiouAEIOU"
c = 0
for ch in a:
    if ch not in vowels and ch != ' ':
        c += 1
print(c)