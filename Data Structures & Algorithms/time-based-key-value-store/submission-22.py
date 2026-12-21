from collections import defaultdict
class TimeMap:

    def __init__(self):
        self.d = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.d[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.d.keys():
            return ""
        if self.d[key][-1][0] <= timestamp:
            return self.d[key][-1][1]
        else:
            l = 0
            r = len(self.d[key])-1
        
            while l < r:
                m = (l+r)//2
                if self.d[key][m][0] == timestamp:
                    return self.d[key][m][1]
                elif self.d[key][m][0] < timestamp:
                    l = m + 1
                else:
                    r = m 



            return self.d[key][l - 1][1] if l > 0 else ""

        # we should find timestamp first if not timestamp_prev

"""
self.d[alice]  = [(1, happy), (2, happy), (3, sad), (4, angry) (t-10 , hola)] 
1 ~ t minimum valid one but we have [1,2,4,8] 

the case where to find 4
the case where to find t+1
"""