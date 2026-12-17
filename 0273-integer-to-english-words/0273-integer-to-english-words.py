class Solution:
    def numberToWords(self, num: int) -> str:
        if num == 0: return "Zero"
        below20 = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Eleven", "Twelve",
        "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"]
        below100 = ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]
        units = ["", "Thousand", "Million", "Billion"]
        
        def helper(num):
            if num == 0: return []
            if num < 20: return [below20[num]]
            if num < 100: return [below100[num // 10]] + helper(num % 10)
            return [below20[num // 100], "Hundred"] + helper(num % 100)

        res = []
        for unit in units:
            chunk = num % 1000
            num = num // 1000
            if chunk:
                res = helper(chunk) + ([unit] if unit else []) + res
        return " ".join(res)
            
      
     
