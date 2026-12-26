class Solution:
    def minCost(self, nums: list[int]) -> int:
        # find continus first, calculate ans
        # tc: O(N) / sc: O(1)
        r = 0
        res = float('inf')
        n = len(nums)
        while r < n:
            start = r
            while r + 1 < n and nums[r] == nums[r + 1]:
                r += 1
            if (start, r) != (0, 0) and (start, r) != (n - 1, n - 1):
                price = (n - (r - start + 1)) * nums[start]
                res = min(res, price)
            r += 1
        return res