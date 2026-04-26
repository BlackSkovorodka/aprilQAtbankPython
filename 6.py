import heapq

a, b, n = map(int, input().split())

cands = []
for _ in range(n):
    x, y = map(int, input().split())
    cands.append((x, y))

# сортируем по разнице x - y по убыванию
cands.sort(key=lambda p: p[0] - p[1], reverse=True)

NEG_INF = -10**30

pref_back = [NEG_INF] * (n + 1)

heap = []
back_sum = 0

for i in range(n):
    x, y = cands[i]
    heapq.heappush(heap, x)
    back_sum += x

    if len(heap) > a:
        back_sum -= heapq.heappop(heap)

    if len(heap) == a:
        pref_back[i + 1] = back_sum

suf_ml = [NEG_INF] * (n + 1)

heap = []
ml_sum = 0

for i in range(n - 1, -1, -1):
    x, y = cands[i]
    heapq.heappush(heap, y)
    ml_sum += y

    if len(heap) > b:
        ml_sum -= heapq.heappop(heap)

    if len(heap) == b:
        suf_ml[i] = ml_sum

result = NEG_INF

for k in range(a, n - b + 1):
    if pref_back[k] != NEG_INF and suf_ml[k] != NEG_INF:
        result = max(result, pref_back[k] + suf_ml[k])

print(result)
