class Solution:
    def isValid(self, s: str) -> bool:
        brackets = []

        for b in s:
            if b in '([{':
                brackets.append(b)
            else:
                if len(brackets) == 0:
                    return False

                if b == ')' and brackets[-1] == '(':
                    brackets.pop(-1)
                    continue
                if b == '}' and brackets[-1] == '{':
                    brackets.pop(-1)
                    continue
                if b == ']' and brackets[-1] == '[':
                    brackets.pop(-1)
                    continue
                    
                return False

        
        return brackets == []
        