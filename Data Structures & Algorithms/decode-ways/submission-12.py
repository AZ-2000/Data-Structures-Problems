def dfs_backtrack_dp(s, idx, dp):
    if idx == len(s):
        return 1
    else:
        if s[idx] == "0":
            return 0 
        if dp[idx] != -1:
            return dp[idx]
        dp[idx] = 0
        dp[idx] += dfs_backtrack_dp(s, idx+1, dp)
        if idx + 1 < len(s) and 10 <= int(s[idx:idx+2]) <= 26:
            dp[idx] += dfs_backtrack_dp(s, idx+2, dp)
    return dp[idx]

class Solution:
    def numDecodings(self, s: str) -> int:
        dp = [-1] * (len(s)+1)
        if s[0] == "0":
            return 0
        dfs_backtrack_dp(s, 0,dp)
        return dp[0] 
