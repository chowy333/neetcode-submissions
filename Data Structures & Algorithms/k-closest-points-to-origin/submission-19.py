"""
checklist

input: 2D list points[i] = [x_i, y_i], k
output: k closest points

if the distance is the same, we should return all of them that has the same distance.
euclidean distance

- test case
[[1,0], [0,1], [1,1]], k = 1; expected output = [[1,0], [0,1]]; k = 2; 

[1, 1 ,2]
1 =

[1, 1, 2^{1/2}] k = 2

distance should be the key to get the all points.

d[1] = [[0,1], [1,0]]


- Proposed solution min_heap

what we need
 - min heap by distance
 - dictionary where key is the distance and values are the points

time complexity: O(klogN) 
space complexity: O(N)

"""
from collections import defaultdict
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        n  = len(points)

        dist_to_points = defaultdict(list)
        dist_list = []
        res = []
        # calculate the distance for every points
        for i in range(n):
            distance = points[i][0]**2 + points[i][1]**2
            dist_to_points[distance].append(points[i])
            dist_list.append(distance)

        # building min_heap
        heapq.heapify(dist_list) 
        # [18, 18, 26] [3,3], [4,-2], [5, -1]
        # find k-th closet point using heappop
        chk = float("inf")
        for i in range(k):
            kth = heapq.heappop(dist_list)
            if chk == kth:
                continue
            res.extend(dist_to_points[kth])
            chk = kth
        # return points in dictionary using distance as a key
        return res

        