class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if len(s) > len(t): 
            return False
        
        for i in range(len(t)):
            if len(s) == 0:
                return True
            if t[i] == s[0]:
                s = s[1:]
        
        return len(s) == 0 
        