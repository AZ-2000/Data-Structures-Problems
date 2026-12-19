def backtrack_dfs(m, i, j, dp):
    if i >= len(m) or j >= len(m[0]):
        return 0
    else:
        if dp[i][j]:
            return dp[i][j]
        dp[i][j] = 1
        if i >0  and m[i][j] > m[i-1][j]:
            dp[i][j] = max(dp[i][j],1 + backtrack_dfs(m, i -1, j, dp))
        if j > 0 and j < len(m[0]) and m[i][j] > m[i][j-1]:
            dp[i][j] = max(dp[i][j],1 + backtrack_dfs(m, i, j-1, dp))
        if i + 1< len(m) and j < len(m[0]) and m[i][j] > m[i+1][j]:
            dp[i][j] = max(dp[i][j],1 + backtrack_dfs(m,i+1,j, dp))
        if  j + 1< len(m[0]) and m[i][j] > m[i][j+1]:
            dp[i][j] = max(dp[i][j],1 + backtrack_dfs(m,i, j+1, dp))
    
    return dp[i][j]


class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        dp = [[0 for _ in range(len(matrix[0]))] for _ in range(len(matrix))]
        res = 1
        for i in range(len(matrix)):
            for j in range(len(matrix[i])):
                res = max(res, backtrack_dfs(matrix, i, j, dp))
        return res