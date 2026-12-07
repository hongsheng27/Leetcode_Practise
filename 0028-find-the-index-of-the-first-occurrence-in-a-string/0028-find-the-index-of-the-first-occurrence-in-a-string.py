class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        # N: len of haystack, M: len of needle
        # O(N * M)
        n = len(needle)
        for i in range(len(haystack) - n + 1):
            if needle == haystack[i:i+n]: # O(M)
                return i
        return -1