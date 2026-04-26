MOD = 1_000_000_007

n, m = map(int, input().split())

b = (m * m - 3 * m + 3) % MOD
f = m * (m - 1) % MOD

pow = pow(b, n - 1, MOD)

result = f * pow % MOD

print(result)