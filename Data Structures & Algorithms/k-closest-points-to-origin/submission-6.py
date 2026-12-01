import math
from collections import defaultdict
import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        n = len(points)
        # use hash map
        h = defaultdict(list)

        for i in range(n):
            dis = math.sqrt(points[i][0]**2 + points[i][1]**2)
            h[dis].append(points[i])
        
        res = list(zip(h.keys(), h.values()))

        heap = []
        
        for i in res:
            heapq.heappush(heap, i)
        #(3: [[0,1],[0,2]])
        result = []

        while len(result) < k:
            p_list = heapq.heappop(heap)[1]

            for i in p_list:
                result.append(i)
            
            if len(result) == k:
                break


        #while len(result) < k:
        #    point_list = heapq.heappop(heap)[1]
        #    
        #    for point in point_list:
        #        result.append(point)
#
        #        if len(result) == k:
        #            break
        return result
        # check distances of every point
        # make tuple to use heap
            # (d, [[0,2], [2,0]])
        


