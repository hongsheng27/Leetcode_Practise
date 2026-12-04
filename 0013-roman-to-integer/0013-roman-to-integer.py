class Solution:
    def romanToInt(self, s: str) -> int:
        romanToInteger = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000,
        }
        r = res = 0
        while r < len(s):
            if (r + 1 < len(s) and s[r] == "I" and s[r + 1] in ("V", "X") or 
                r + 1 < len(s) and s[r] == "X" and s[r + 1] in ("L", "C") or
                r + 1 < len(s) and s[r] == "C" and s[r + 1] in ("D", "M")):
                res += (romanToInteger[s[r + 1]] - romanToInteger[s[r]])
                r += 1
            else:
                res += romanToInteger[s[r]]
            r += 1
        return res
