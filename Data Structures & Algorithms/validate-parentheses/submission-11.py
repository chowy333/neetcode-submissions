class Solution:
    def isValid(self, s: str) -> bool:
        
        h = {}
        p_list = [("(",")"), ("{","}"), ("[","]")]
     
        for p in p_list:
            h[p[0]] = p[1]

        stack = []
        if s[0] == "}" or s[0] == "]" or s[0] == ")":
            return False

        if len(s) < 2:
            return False 

        for p in s:
            if p in h:
                stack.append(p)
            elif stack and h[stack[-1]] == p:
                stack.pop()
            else:
                return False

        return True if not len(stack) else False
 
#[]()
