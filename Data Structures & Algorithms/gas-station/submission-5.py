class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:

        n = len(gas)
        remain_gas = []

        for i in range(n):
            remain_gas.append(gas[i]-cost[i])

        if sum(remain_gas) < 0:
            return -1
        
        total = 0
        res = 0

        for i in range(n):
            total += (gas[i] - cost[i])

            if total < 0:
                total = 0
                res = i+1 
        
        return res