def backtrack_dfs(n, i, j, dp):
    if i + 1 >= j:
        return 0
    if dp[i][j] != -1:
        return dp[i][j]
    dp[i][j] = 0
    for k in range(i+1, j):
        prod = n[k] * n[i] * n[j]
        left = backtrack_dfs(n, i, k, dp)
        right = backtrack_dfs(n, k, j, dp)
        dp[i][j] = max(dp[i][j], left + right + prod)
    return dp[i][j]

class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        nums = [1] + nums + [1]
        dp = [[-1 for _ in range(len(nums))] for _ in range(len(nums))]
        return backtrack_dfs(nums, 0, len(nums)-1, dp)





