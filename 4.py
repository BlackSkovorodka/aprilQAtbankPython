n = int(input())
p = list(map(int, input().split()))

left = [0] * n
min_price = p[0]

for i in range(1, n):
    left[i] = max(left[i - 1], p[i] - min_price)
    min_price = min(min_price, p[i])

right = [0] * n
max_price = p[n - 1]

for i in range(n - 2, -1, -1):
    right[i] = max(right[i + 1], max_price - p[i])
    max_price = max(max_price, p[i])

result = 0

for i in range(n):
    result = max(result, left[i] + right[i])

print(result)