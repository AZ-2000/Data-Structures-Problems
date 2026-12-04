def dfs_backtrack_dp(coins, amount, idx, dp):
    if amount == 0:
        return 0
    if amount < 0 or idx == len(coins):
        return float("inf")
    if (amount,idx) in dp:
        return dp[(amount,idx)]
    
    take = 1 + dfs_backtrack_dp(coins, amount-coins[idx], idx, dp)
    skip = dfs_backtrack_dp(coins, amount, idx+1, dp)
    
    dp[(amount,idx)] = min(take, skip)
    return dp[(amount,idx)]

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = {}
        res = dfs_backtrack_dp(coins, amount, 0, dp)
        if res != float("inf"):
            return res
        else:
            return -1
        
        
        
        