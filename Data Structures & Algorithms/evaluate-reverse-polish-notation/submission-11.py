class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        n = len(tokens)

        operators = set(["+", "-", "*", "/"])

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
                    stack.append(res)
                elif char == "-":
                    res = first - second
                    stack.append(res)
                elif char == "*":
                    res = first * second
                    stack.append(res)
                else:
                    res = first / second
                    stack.append(int(res)) 
        
        return stack[0]
