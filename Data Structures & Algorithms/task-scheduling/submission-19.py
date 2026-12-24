"""
- checklist
when both X,Y not available, do cool
when missing


- test case
"X", "X", "Y", "Y"; n = 2 "X" - "Y" - cool - "X" - "Y"

"X" "X", n = 2 ; "X" - cool - cool - "X"

"X" "Y", n = 2 ; "X" - "Y" 

- Solution
max heap, more tasks serves first.
check how many task remaining
check task is available or we should do cool

time = 0
max_heap = [[-2, "X", 0], [-2, "Y", 0]]

if element[2] <= time; popleft from the queue and get back to the max_heap


when max_heap pop, if element[0] == 0 then no need to use queue, else frequency should be up and time should be updated (element[2] + n + 1).

time += 1
queue = [[-1, "X", 3], [-1, "Y", 2]]



(n_f, task, cool)
n_f: negative frequency for max heap
task: task ex) "A", "X"
time: available time to go to the max heap

"""
from collections import Counter, deque
import heapq
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        l = len(tasks)

        if l == 1 or n == 0:
            return l
        
        # building max_heap by freq
        Cnt = Counter(tasks)
        max_heap = []
        for key, value in Cnt.items():
            max_heap.append((-value, key, 0))
        
        heapq.heapify(max_heap)
        q = deque()
        num_re = l
        time = 0 
        while num_re != 0:

            if q and q[0][2] <= time:
                n_f, key, t = q.popleft()
                heapq.heappush(max_heap, (n_f, key, t))
            
            if max_heap:
                n_f, key, t = heapq.heappop(max_heap)
                if n_f + 1 != 0:
                    q.append((n_f+1, key, time+n+1))
                num_re -= 1
           
            time += 1
        return time
"""
- test case
"X", "X", "Y", "Y"; n = 2 "X" - "Y" - cool - "X" - "Y"
max_heap = [[-2, "X", 0], [-2, "Y", 0]]
num_re = 4

time = 0
max_heap = [[-2, "Y", 0]]]
q = ([-1, "X", 3(2+1)])
num_re = 3

time = 1
max_heap = []
q = ([-1, "X", 2+1], [-1, "Y", 1+2+1])
num_re = 2

time = 2
num_re = 2

time = 3
q = ([-1, "Y", 1+2+1])
max_heap = []
num_re = 1


time = 4
max_heap = []
num_re = 0


time = 5
"""
            