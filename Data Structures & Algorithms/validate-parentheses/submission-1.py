class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        Open = [")", "]", "}"]
        Close = ["(","[","{"]
        Dic = dict(zip(Open, Close))

        for c in s:
            if c == "(" or c == "[" or c == "{":
                stack.append(c)
            else:
                if len(stack) == 0:
                    return False
                else:
                    a = stack.pop() 
                    # compare a { with c } 
                    if Dic[c] != a:
                        return False
        if len(stack) != 0:
            return False

        return True