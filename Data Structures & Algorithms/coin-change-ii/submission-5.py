def backtrack_dfs_dp(idx, amount, coins, dp):
    if amount == 0:
        return 1
    if idx == len(coins) or amount < 0:
        return 0
    if (amount,idx) in dp:
        return dp[(amount,idx)]
    else:
        dp[(amount,idx)] = 0
        take = backtrack_dfs_dp(idx,amount-coins[idx],coins,dp)
        skip = backtrack_dfs_dp(idx+1, amount, coins, dp)
        
        dp[(amount,idx)] = take + skip
    return dp[(amount,idx)]
class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = {}
        return backtrack_dfs_dp(0,amount, coins, dp)
        