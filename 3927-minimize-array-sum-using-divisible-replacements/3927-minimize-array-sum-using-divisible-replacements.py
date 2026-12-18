class Solution:
    def minArraySum(self, nums: list[int]) -> int:
        nums.sort()
        maxNumber = max(nums)
        numsSet = set(nums)
        best = {}
        for num in nums:
            if num in best: continue
            for v in range(num, maxNumber + 1, num):
                if v in numsSet and v not in best:
                    best[v] = num
        return sum([best[num] for num in nums])
        
     