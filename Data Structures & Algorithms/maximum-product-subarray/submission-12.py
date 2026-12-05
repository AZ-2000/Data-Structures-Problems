class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        maxprod = 1
        minprod = 1
        best = max(nums)
        for i in range(len(nums)):
            if nums[i] == 0:
                maxprod, minprod = 1,1
                continue
            tmp = maxprod * nums[i]
            maxprod = max(nums[i], maxprod * nums[i], minprod*nums[i])
            minprod = min(nums[i], tmp, minprod * nums[i]) #using the tmp variable to store the previous maximum product to calculate the CURRENT minimum
            best = max(best, maxprod)
        return best



