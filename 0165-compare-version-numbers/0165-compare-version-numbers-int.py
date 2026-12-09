class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        v1 = version1.split(".")
        v2 = version2.split(".")
        lenV1 = len(v1)
        lenV2 = len(v2)
        length = max(lenV1, lenV2)
        i = 0
        while i < length:
            n1 = int(v1[i]) if i < lenV1 else 0 
            n2 = int(v2[i]) if i < lenV2 else 0 
            if n1 < n2:
                return -1
            elif n1 > n2:
                return 1
            
            i += 1
        return 0