
m = int(input("Enter rows: "))
n = int(input("Enter columns: "))

a = []
for i in range(m):
    a.append(list(map(int, input().split())))

dp = [[0]*n for i in range(m)]

dp[0][0] = a[0][0]

for i in range(m):
    for j in range(n):
        if i == 0 and j == 0:
            continue
        elif i == 0:
            dp[i][j] = a[i][j] + dp[i][j-1]
        elif j == 0:
            dp[i][j] = a[i][j] + dp[i-1][j]
        else:
            dp[i][j] = a[i][j] + min(dp[i-1][j], dp[i][j-1])

print("Minimum Cost:", dp[m-1][n-1])

