class TimeMap:

    def __init__(self):
        self.h = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        # store key value time stamp
        # if key is not seen
        if key not in self.h:
            self.h[key] = []
        
        self.h[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.h.keys():
            return ""

        vals = self.h[key]
        n = len(vals)
        l = 0
        r = n-1
        res = ""

        while l <= r:
            m = (l+r)//2
            if vals[m][0] <= timestamp:
                res = vals[m][1]
                l = m+1
            else: 
                r = m-1
        return res

        # find the largest time stamp and return the corresponding value
