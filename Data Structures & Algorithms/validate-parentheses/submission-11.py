class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closeToOpen = {')': '(', '}': '{', ']': '['}

        for b in s:
            if b in closeToOpen.values():
                stack.append(b)
            else:
                if len(stack) == 0:
                    return False
                if stack[-1] == closeToOpen[b]:
                    stack.pop()
                    continue
                return False
        
        return stack == []
        