class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        s = []
        n = len(tokens)

        for i in range(n):
            if tokens[i] not in ["+", "-", "*", "/"]:
                s.append(tokens[i])
            else:
                a = s.pop() # 4
                b = s.pop() # 9 
                if tokens[i] == "+":
                    s.append(int(a) + int(b))
                elif tokens[i] == "-":
                    s.append(int(b)- int(a))
                elif tokens[i] == "*":
                    s.append(int(b) * int(a))
                else:
                    s.append(int(b) / int(a))
        
        return int(s.pop())

        #for loop 
            #if each token isalnum True stack

            #else: pop all values and operate and push to the stack



            