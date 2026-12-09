class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        def toNum(s):
            num = 0
            for ch in s:
                num = num * 10 + (ord(ch) - ord("0"))
            return num
        v1 = version1.split(".")
        v2 = version2.split(".")
        lenV1 = len(v1)
        lenV2 = len(v2)
  
        for i in range(max(lenV1, lenV2)):
            n1 = toNum(v1[i]) if i < lenV1 else 0
            n2 = toNum(v2[i]) if i < lenV2 else 0
            if n1 < n2:
                return -1
            elif n1 > n2:
                return 1
            
        return 0