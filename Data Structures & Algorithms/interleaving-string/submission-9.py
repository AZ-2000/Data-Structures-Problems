def backtrack_dfs(s1,s2,s3, i, j, k, dp):
    if i == len(s1) and j == len(s2):
        return True
    if k == len(s3):
        return False
    else:
        if dp[i][j] is not None:
            return dp[i][j]
        dp[i][j] = False
        if i < len(s1) and s3[k] == s1[i]:
            dp[i][j] = backtrack_dfs(s1,s2,s3, i + 1, j ,k +1, dp)
        if j < len(s2) and s3[k] == s2[j]:
            dp[i][j] = dp[i][j] or backtrack_dfs(s1,s2,s3, i, j+1, k+1, dp)
        return dp[i][j]

class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if s3 == s1 == s2 == "":
            return True
        if len(s1) + len(s2) != len(s3):
            return False
        dp = [[None for _ in range(len(s2) + 1)] for _ in range(len(s1) + 1)]
        return backtrack_dfs(s1,s2,s3, 0, 0, 0, dp)