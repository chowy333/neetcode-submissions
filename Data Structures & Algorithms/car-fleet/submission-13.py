class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        n = len(position)

        t_arrival = []

        for i in range(n):
            t = (target-position[i])/speed[i]
            t_arrival.append(t)
        
        l = list(tuple(zip(position, t_arrival)))

        l.sort(reverse=True)

        res = []

        for i in range(n):
            if res:
                if res[-1][1] >= l[i][1]:
                    continue
                else:
                    res.append(l[i])
            else:
                res.append(l[i])
        
        return len(res)