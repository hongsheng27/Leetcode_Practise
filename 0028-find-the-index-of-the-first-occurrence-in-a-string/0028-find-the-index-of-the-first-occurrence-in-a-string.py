class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        # N: len of haystack, M: len of needle
        # O(N * M)
        m = len(needle)
        for i in range(len(haystack) - m + 1):
            j = 0
            isPass = True
            while j < len(needle):
                if haystack[i + j] != needle[j]: 
                    isPass = False
                    break
                j += 1
            if isPass:
                return i 
        return -1