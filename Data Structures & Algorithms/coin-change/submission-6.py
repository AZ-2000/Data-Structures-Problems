def backtrack_dfs(coins,idx, amount,dp):
    if amount == 0:
        return 0
    if amount < 0 or idx == len(coins):
        return float("inf")
    else:
        if (amount,idx) in dp:
            return dp[(amount,idx)]
        take = 1 + backtrack_dfs(coins,idx,amount-coins[idx], dp)
        skip = backtrack_dfs(coins,idx+1, amount, dp)
        dp[(amount,idx)] = min(take, skip)
    return dp[(amount,idx)]

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = {}
        res = backtrack_dfs(coins,0,amount,dp)

        return res if res!= float("inf") else -1
        
        
        