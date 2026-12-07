class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 == 1:
            return False
        else:
            target = sum(nums)//2
            if target in nums:
                return True
            else:
                dp = set()
                dp.add(0)
                for n in nums:
                    new_dp = set()
                    for i in dp:
                        t = n + i
                        new_dp.add(t)
                        new_dp.add(i)
                    dp = new_dp
                    if target in dp:
                        return True
                return False

                    

                        
                        
