class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        lastIndex = {}
        for i, ch in enumerate(s):
            lastIndex[ch] = i
        l = r = farnest =0
        res = []
        while r < len(s):
            farnest = max(farnest, lastIndex[s[r]])
            if r == farnest:
                res.append(r - l + 1)
                l = r + 1
            r += 1
        if len(s) - l > 0:
            res.append(len(s) - l)
        return res