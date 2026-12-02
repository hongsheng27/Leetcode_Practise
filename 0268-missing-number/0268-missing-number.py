class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        res = 0
        for i in nums:
            res ^= i
        for i in range(len(nums) + 1):
            res ^= i
        return res