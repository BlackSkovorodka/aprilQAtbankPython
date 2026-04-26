s = input().strip()
n = len(s)

text = s[::-1] + 'a' * n

pf = [0] * n
for i in range(1, n):
    j = pf[i - 1]
    while j > 0 and s[i] != s[j]:
        j = pf[j - 1]
    if s[i] == s[j]:
        j += 1
    pf[i] = j

found = False
j = 0
for i in range(len(text)):
    while j > 0 and text[i] != s[j]:
        j = pf[j - 1]
    if text[i] == s[j]:
        j += 1
    if j == n:
        found = True
        break

print("Yes" if found else "No")