class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        v1 = version1.split(".")
        v2 = version2.split(".")
        lenV1 = len(v1)
        lenV2 = len(v2)
  
        for i in range(max(lenV1, lenV2)):
            n1 = 0
            if i < lenV1:
                for ch in v1[i]:
                    n1 = n1 * 10 + (ord(ch) - ord("0"))
            n2 = 0
            if i < lenV2:
                for ch in v2[i]:
                    n2 = n2 * 10 + (ord(ch) - ord("0"))

            if n1 < n2:
                return -1
            elif n1 > n2:
                return 1
            
        return 0