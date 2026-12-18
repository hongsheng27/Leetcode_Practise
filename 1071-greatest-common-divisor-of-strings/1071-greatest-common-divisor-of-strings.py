class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        len1 = len(str1)
        len2 = len(str2)
        n = min(len1, len2)
        for m in range(n, 0, -1):
            base = str1[:m]
            print(base)
            if (len1 % m == 0 and base * (len1 // m) == str1 and
                len2 % m == 0 and base * (len2 // m) == str2):
                return base
        return ""