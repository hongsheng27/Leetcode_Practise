class Solution:
    def numUniqueEmails(self, emails: list[str]) -> int:
        seen = set()
        for email in emails:
            front, back = email.split('@')
            key = "".join([c if c.isalnum() else "" for c in front.split("+")[0]]) + '@' + back
            seen.add(key)
        return len(seen)
        