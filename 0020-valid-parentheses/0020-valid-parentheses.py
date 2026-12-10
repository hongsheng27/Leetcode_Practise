class Solution:
    def isValid(self, s: str) -> bool:
        # if open, palce to stack
        # if close match open, pop
        # if close can't match, return False
        stack = []
        closeToOpen = {
            ")": "(",
            "}": "{",
            "]": "["
        }
        for c in s:
            if c not in closeToOpen:
                stack.append(c)
            else:
                if stack and closeToOpen[c] == stack[-1]:
                    stack.pop()
                else:
                    return False
        return len(stack) == 0
