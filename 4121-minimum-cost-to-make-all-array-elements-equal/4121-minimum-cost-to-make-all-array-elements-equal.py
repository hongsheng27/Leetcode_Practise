class Solution:
    def minCost(self, nums: list[int]) -> int:
        # minimal prefix & minimal suffix
        # i, nums[i] & 
        r = 0
        res = float('inf')
        while r < len(nums):
            start = r
            while r + 1 < len(nums) and nums[r] == nums[r + 1]:
                r += 1
            if not (start == r and (r == 0 or r == len(nums) - 1)):
                price = (len(nums) - (r - start + 1)) * nums[start]
                res = min(res, price)
            r += 1
        return res