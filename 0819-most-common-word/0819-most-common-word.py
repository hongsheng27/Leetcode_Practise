class Solution:
    def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:
        cleanChars = [ch.lower() if ch.isalnum() else " " for ch in paragraph]
        words = "".join(cleanChars).split()
        bannedSet = set(banned)
        count = defaultdict(int)
        for word in words:
            if word in bannedSet: continue
            count[word] += 1
        return max(count.items(), key=lambda item: item[1])[0]