class Solution:
    def climbStairs(self, n: int) -> int:
        one_step = 1
        two_step = 1
        total = 1
        for i in range(2, n+1):
            total = one_step + two_step
            one_step = two_step
            two_step = total 
        return total
            
