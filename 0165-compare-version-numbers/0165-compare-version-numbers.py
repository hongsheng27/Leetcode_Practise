class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        one = version1.split(".")
        two = version2.split(".")
        lenOne = len(one)
        lenTwo = len(two)
        length = max(lenOne, lenTwo)
        r = 0
        while r < length:
            o = int(one[r]) if r < lenOne else 0 
            t = int(two[r]) if r < lenTwo else 0 
            if o < t:
                return -1
            elif o > t:
                return 1
            
            r += 1
        return 0