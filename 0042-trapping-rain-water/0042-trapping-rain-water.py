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
                res += max(maxL - height[l + 1], 0)
                l += 1
            else:
                maxR = max(maxR, height[r])
                res += max(maxR - height[r - 1], 0)
                r -= 1
        return res
