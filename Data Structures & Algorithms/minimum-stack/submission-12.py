class MinStack():
    def __init__(self):
        self.stack = []
    def push(self, val:int):
        if self.stack:
            # we should compare the top one
            if self.stack[-1][1] > val:
                self.stack.append((val, val))
            else:
                self.stack.append((val, self.stack[-1][1]))
        else:
            self.stack.append((val, val))

    def pop(self):
        self.stack.pop()
    def top(self)->int:
        return self.stack[-1][0]
    def getMin(self)->int:
        return self.stack[-1][1]