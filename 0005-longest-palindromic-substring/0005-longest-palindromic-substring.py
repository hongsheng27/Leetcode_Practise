class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = ""
        for i in range(len(s)):
            for l, r in [(i, i), (i, i + 1)]:
                if r < len(s) and s[l] != s[r]: continue
                while l - 1 >= 0 and r + 1 < len(s) and s[l - 1] == s[r + 1]:
                    l -= 1
                    r += 1
                if r - l + 1 > len(res):
                    res = s[l: r+1]
        return res