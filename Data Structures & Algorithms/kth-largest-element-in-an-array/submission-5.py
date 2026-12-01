import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        n = len(nums)
        heap = []
        for i in range(n):
            heapq.heappush(heap,-nums[i])
        
        cnt = 0
        while cnt < k :
            res = -heapq.heappop(heap)
            cnt += 1
        return res