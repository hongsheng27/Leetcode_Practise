class Solution:
    def numberToWords(self, num: int) -> str:
        if num == 0: return "Zero"
        bellow20 = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Eleven", "Twelve",
        "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen", ]
        bellow100 = ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]
        unit = ["", "Thousand", "Million", "Billion"]

        def helper(number):
            if number == 0: return []
            if number < 20: return [bellow20[number]]
            if number < 100: return [bellow100[number // 10]] + helper(number % 10)
            return [bellow20[number // 100], "Hundred"] + helper(number % 100)
    
        res = deque()
        for u in unit:
            part = num % 1000
            num = num // 1000

            if part:
                res.appendleft(" ".join(helper(part) + ([u] if u else [])))
        return " ".join(res)

