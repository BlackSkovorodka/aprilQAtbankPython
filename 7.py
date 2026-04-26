n, x = map(int, input().split())
a = list(map(int, input().split()))

candidates = [x]
seen = {x}

for value in a:
    y = ((x + value - 1) // value) * value
    if y not in seen:
        candidates.append(y)
        seen.add(y)

result = 10 ** 30

for y in candidates:
    cy = 0
    vy = y

    for value in reversed(a):
        cy += vy // value
        vy %= value

    cx = 0
    vx = y - x

    for value in reversed(a):
        cx += vx // value
        vx %= value

    result = min(result, cy + cx)

print(result)