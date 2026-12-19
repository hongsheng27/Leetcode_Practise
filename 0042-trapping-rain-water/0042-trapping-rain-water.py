class Solution:
    def trap(self, height: list[int]) -> int:
        stack = []
        res = 0
        for i in range(len(height)):
            while stack and height[stack[-1]] < height[i]:
                ground = height[stack.pop()]
                if stack:
                    h = min(height[stack[-1]], height[i])
                    w = i - stack[-1] - 1
                    res += w * max(0, (h - ground))
            stack.append(i)
        return res

