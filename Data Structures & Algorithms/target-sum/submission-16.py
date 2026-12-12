def backtrack_dfs_dp(idx, nums, target, dp):
    if target == 0 and idx == len(nums):
        return 1
    if idx >= len(nums):
        return 0
    if (target, idx) in dp:
        return dp[(target,idx)]
    else:
        dp[(target,idx)] = 0
        plus = backtrack_dfs_dp(idx+1, nums, target - nums[idx], dp)
        minus = backtrack_dfs_dp(idx+1, nums, target + nums[idx], dp)
        dp[(target,idx)] = plus + minus
    return dp[(target,idx)]

class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = {}
        return backtrack_dfs_dp(0, nums, target, dp)