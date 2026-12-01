class Solution:
    def isValid(self, s: str) -> bool:
        
        h = {}
        h["("] = ")"
        h["{"] = "}"
        h["["] = "]"

        n = len(s)
        if n % 2 == 1:
            return False

        if s[0] == ")" or s[0] == "}" or s[0] == "]":
            return False
        
        stack = []

        for char in s:
            if char == "(" or char == "[" or char == "{":
                stack.append(char)
            else:
                if stack:
                    prev = stack.pop()
                    if h[prev] != char:
                        return False
    
        return False if stack else True