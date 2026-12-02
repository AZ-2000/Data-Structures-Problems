class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        prod = 1
        negprod = 1
        best = max(nums)
        for i in range(len(nums)):
            if nums[i] == 0:
                prod, negprod = 1,1
                continue
            tmp = prod * nums[i]
            prod = max(nums[i], prod*nums[i],negprod*nums[i])
            negprod = min(nums[i], negprod*nums[i], tmp)
            best = max(best, prod)
        return best

