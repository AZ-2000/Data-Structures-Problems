def backtrack_dfs(s, t, i, j,matches, dp):
    if matches == 0: 
        return 1
    if i == len(s) or j == len(t):
        return 0
    if dp[i][j] != -1:
        return dp[i][j]
    dp[i][j] = 0
    if s[i] == t[j]:
        dp[i][j] +=  backtrack_dfs(s, t, i + 1, j + 1, matches - 1, dp)
    dp[i][j] += backtrack_dfs(s,t, i + 1, j, matches,dp)
    return dp[i][j]
        

class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        dp = [[-1 for _ in range(len(t))] for _ in range(len(s))]
        if len(t) > len(s):
            return 0
        res = backtrack_dfs(s, t, 0, 0, len(t), dp)
        return res

