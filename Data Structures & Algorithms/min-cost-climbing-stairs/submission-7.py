class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        one_step = 0
        two_step = 0
        for i in range(2, len(cost)+1):
            min_cost = min(two_step + cost[i-2], one_step + cost[i-1])
            two_step = one_step
            one_step = min_cost
        return min_cost

            