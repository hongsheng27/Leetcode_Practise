class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        countS = {}
        for ch in s:
            if ch not in countS:
                countS[ch] = 0
            countS[ch] += 1
        countT = {}
        for ch in t:
            if ch not in countT:
                countT[ch] = 0
            countT[ch] += 1
        return countS == countT