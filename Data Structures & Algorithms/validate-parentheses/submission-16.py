class Solution:
    def isValid(self, s: str) -> bool:
        
        d = {"}":"{", "]":"[", ")":"("}

        stack = []

        for char in s:
            if stack and char in d:
                p = stack.pop()
                if d[char] != p:
                    return False
                else:
                    continue
            stack.append(char)
        
        return True if not stack else False