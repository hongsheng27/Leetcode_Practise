class Solution:
    def numEquivDominoPairs(self, dominoes: list[list[int]]) -> int:
        # C x get 2
        count = defaultdict(int)
        for first, second in dominoes:
            if first > second:
                first, second = second, first
            key = tuple((first, second))
            count[key] += 1
        res = 0
        for freq in count.values():
            res += freq * (freq - 1) // 2
        return res
