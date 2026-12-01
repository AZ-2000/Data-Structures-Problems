class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)==1:
            return nums[0]
        first = nums[0]
        second = max(first, nums[1])
        tmp = max(first, second)
        for i in range(2,len(nums)):
            tmp = max(first+nums[i],second)
            first = second
            second = tmp
            print(tmp)
        return tmp