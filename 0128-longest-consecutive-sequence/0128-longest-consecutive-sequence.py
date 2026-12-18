class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        numsSet = set(nums)
        res = 0
        for num in list(numsSet):
            if num - 1 not in numsSet:
                length = 0
                while num in numsSet:
                    length += 1
                    num += 1
                res = max(res, length)
        return res