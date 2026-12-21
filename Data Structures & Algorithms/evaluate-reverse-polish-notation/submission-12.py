class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        n = len(tokens)

        operators = {"+", "-", "*", "/"}

        stack = []

        for char in tokens:
            if char not in operators:
                stack.append(int(char))
            
            else: # operator
                if stack:
                    second = stack.pop()
                    first =  stack.pop()
                if char == "+":
                    res = first + second
                elif char == "-":
                    res = first - second
                elif char == "*":
                    res = first * second
                else:
                    res = int(first / second)
                
                stack.append(res)
        
        return stack[0]
