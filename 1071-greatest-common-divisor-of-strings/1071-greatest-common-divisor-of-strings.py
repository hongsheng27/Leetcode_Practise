class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        if len(str1) < len(str2): str1, str2 = str2, str1
        lenStr1 = len(str1)
        lenStr2 = res = len(str2)
        while res:
            if ((lenStr2 % res == 0 and str2 == str2[:res] * (lenStr2 // res)) and
                (lenStr1 % res == 0 and str1 == str2[:res] * (lenStr1 // res))): 
                return str2[:res]
            res -= 1
        return ""


        