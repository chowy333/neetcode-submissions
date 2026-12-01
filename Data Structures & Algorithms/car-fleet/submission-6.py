class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        z = list(zip(position, speed))
        z.sort(reverse = True)

        stack = []
        c_ahead = (target - z[0][0]) / z[0][1]
        for i in range(len(z)):
            t = (target-z[i][0])/z[i][1]
            stack.append(t)
            if len(stack) >=2 and stack[-1] <= stack[-2]:
                stack.pop() 
         
        return len(stack)

t = 1



    #   0 1 2 3 4 5 6 7 8 9 10
    #  c2 c1    c0   c3
#
    #  # if no overlap and get to the target at the same time- number of fleet: 1
    #  # if car behind so fast, but cannot pass the car ahead.
    #  1 4 7 10 t = 3
    #  4 6 8 10 t= 3 
#
#
    #  4
    #  
    #  4 6 8 10
    #  1 3 5 7 9 10
    #  0 1 2 3 4 5 6 7 8 9 10
    #  7 8 9 10
#
#
    #  [4, 3, 1] [2, 3, 5] 10
    #
    #4 6 8 10   t = 3
    #3 6 8(9) 10 t = 2.x
    #1 6 8 10  t = 1. x