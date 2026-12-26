class Solution:
    def minCost(self, nums: list[int]) -> int:
        # find continus first, calculate ans
        # tc: O(N) / sc: O(1)
        l = r = 0
        res = float('inf')
        while r < len(nums):
            while r < len(nums) and nums[r] == nums[l]:
                r += 1
            if not (l == 0 and r == 1 or l == len(nums) - 1):
                res = min(res, nums[l] * (len(nums) - (r - l)))
            l = r
        return res
