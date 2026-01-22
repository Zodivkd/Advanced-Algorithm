def max_points(tiles):
    tiles = [1] + tiles + [1]
    n = len(tiles)
    dp = [[0]*n for _ in range(n)]

    for length in range(2, n):
        for i in range(n-length):
            j = i + length
            for k in range(i+1, j):
                dp[i][j] = max(dp[i][j],
                               dp[i][k] + dp[k][j] + tiles[i]*tiles[k]*tiles[j])
    return dp[0][n-1]


print(max_points([3,1,5,8]))  # 167
