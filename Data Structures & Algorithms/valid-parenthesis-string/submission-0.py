"""
if the difference between the number of ( and ) is larger than * then it's false

((****)
**((): invalid
**)(): valid
(**() valid ) ""
(*(*) valid ) ""
((**) valid ) ""
(()** valid ) "" 
if its 
"""

from collections import Counter

class Solution:
    def checkValidString(self, s: str) -> bool:
        left = []
        star = []

        for i, char in enumerate(s):
            if char == "(":
                left.append(i)
            elif char == "*":
                star.append(i)
            else:
                if not left and not star:
                    return False
                if left:
                    left.pop()
                else:
                    star.pop()
        
        while left and star:
            if left.pop() > star.pop():
                return False
        return True if not left else False
            
