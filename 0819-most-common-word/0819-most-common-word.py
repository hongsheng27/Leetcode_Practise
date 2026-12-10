class Solution:
    def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:
        cleanChars = [c.lower() if c.isalnum() else " " for c in paragraph]
        words = "".join(cleanChars).split()
        bannedSet = set(banned)
        candidates = list(filter(lambda item: item[0] not in bannedSet, Counter(words).items()))
        return max(candidates, key=lambda item: item[1])[0]

     