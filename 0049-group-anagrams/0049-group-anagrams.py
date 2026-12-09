class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = defaultdict(list)
        for word in strs:
            charCount = [0] * 26
            for i in range(len(word)):
                charCount[ord(word[i]) - ord("a")] += 1
            groups[tuple(charCount)].append(word)
        return list(groups.values())
            