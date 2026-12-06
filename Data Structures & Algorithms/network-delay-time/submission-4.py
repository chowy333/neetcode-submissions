import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        
        
        adj = defaultdict(list)
        visited = set()

        for ui, vi, wi in times:
            adj[ui].append((vi,wi))

        res = 0
        min_heap = [(0, k)]

        while min_heap: 
            pre_cost, node = heapq.heappop(min_heap)
            if node in visited:
                continue
        
            visited.add(node)
            res = max(res, pre_cost)
            
            for v, cur_cost in adj[node]:
                if v not in visited:    
                    heapq.heappush(min_heap, (pre_cost+cur_cost,v))
            
        return res if len(visited) == n else -1