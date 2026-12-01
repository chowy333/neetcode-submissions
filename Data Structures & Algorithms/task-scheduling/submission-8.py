from collections import Counter, deque
import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        count = Counter(tasks)

        maxHeap = [-cnt for cnt in count.values()]
        heapq.heapify(maxHeap)

        time = 0
        q = deque() 

        while maxHeap or q:
            time += 1

            if maxHeap:
                e = 1 + heapq.heappop(maxHeap)
                
                if e: 
                    q.append([e,time+n])
            
            if q and q[0][1] == time:
                s = q.popleft()[0]
                heapq.heappush(maxHeap, s)
           
        return time


        # most frequent one first

        # send over to queue for cooling time

        # if cooling time is over then replace it to the heap








        count = Counter(tasks)
        maxHeap = [-cnt for cnt in count.values()]
        heapq.heapify(maxHeap)

        time = 0
        q = deque()

        while maxHeap or q:
            time += 1

            # Execute one available task
            if maxHeap:
                cnt = 1 + heapq.heappop(maxHeap)

                if cnt:
                    q.append([cnt, time + n])

            # Check whether cooldown finished
            if q and q[0][1] == time:
                heapq.heappush(maxHeap, q.popleft()[0])

        return time