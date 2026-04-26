n = int(input())
s = input().strip()

dp = [[0] * n for _ in range(n)]

for i in range(n):
    if s[i] in "TOI":
        dp[i][i] = 0
    else:
        dp[i][i] = 1

for length in range(2, n + 1):
    for i in range(n - length + 1):
        j = i + length - 1

        opt1 = dp[i + 1][j] + 1
        opt2 = dp[i][j - 1] + 1

        match_cost = float("inf")
        for c in "TOI":
            cost = (s[i] != c) + (s[j] != c)
            match_cost = min(match_cost, cost)

        opt3 = (0 if length == 2 else dp[i + 1][j - 1]) + match_cost
        dp[i][j] = min(opt1, opt2, opt3)

print(dp[0][n - 1])