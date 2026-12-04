class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        # -4 -1 1 2
        nums.sort()
        res = float('-inf')
        for i in range(len(nums)):
            l = i + 1
            r = len(nums) - 1
            while l < r:
                total = nums[i] + nums[l] + nums[r]
                diff = abs(target - total)
                if total == target: 
                    return target
                elif total < target:
                    l += 1
                else:
                    r -= 1
                if diff < abs(target - res):
                    res = total
        return res


