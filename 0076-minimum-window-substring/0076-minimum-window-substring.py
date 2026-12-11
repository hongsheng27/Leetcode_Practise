class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # record after having == len t
        # shrink after full
        # memorize l and r
        if len(s) < len(t): return ""
        count = Counter(t)
        l = r = have = 0
        minPointer = [0, float('inf')]
        while r < len(s):
            if s[r] in count:
                count[s[r]] -= 1
                if count[s[r]] == 0: have += 1

            while have == len(count):
                if r - l < minPointer[1] - minPointer[0]:
                    minPointer = [l, r]
                if s[l] in count:
                    count[s[l]] += 1
                    if count[s[l]] == 1:
                        have -= 1
                l += 1
            r += 1
        if minPointer[1] == float('inf'): return ""
        return s[minPointer[0]: minPointer[1] + 1]
        