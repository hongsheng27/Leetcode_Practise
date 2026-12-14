class Solution:
    def trap(self, height: list[int]) -> int:
        l = 0
        r = len(height) - 1
        maxL = height[l]
        maxR = height[r]
        res = 0
        while l < r:
            if height[l] <= height[r]:
                maxL = max(maxL, height[l])
                l += 1
                res += max(maxL - height[l], 0)
            else:
                maxR = max(maxR, height[r])
                r -= 1
                res += max(maxR - height[r], 0)
        return res
