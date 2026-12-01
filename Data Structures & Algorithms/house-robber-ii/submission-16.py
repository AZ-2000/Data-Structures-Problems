class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        first_first = 0
        second_first = 0

        for i in range(1, len(nums)):
            tmp = max(nums[i] + first_first, second_first)
            first_first = second_first
            second_first = tmp

        first_second = 0
        second_second = 0

        for i in range(len(nums)-1):
            tmp_2 = max(first_second+nums[i], second_second)
            first_second = second_second
            second_second = tmp_2

        return max(tmp, tmp_2)
            
