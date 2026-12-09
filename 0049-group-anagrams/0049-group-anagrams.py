class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        count = defaultdict(list)
        for word in strs:
            board = [0] * 26
            for i in range(len(word)):
                board[ord(word[i]) - ord("a")] += 1
            count[tuple(board)].append(word)
        return list(count.values())
            