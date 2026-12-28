"""
choose which gas station to start

bigger gas-cost



[-1,-1, 1]

gas-station = [-4, 1, 1, -1, 3]
gas-cost = [-1,0,-1,3]
"""


class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:

            n = len(gas)
            r_gas = [gas[i]-cost[i] for i in range(n)]
            if sum(r_gas) < 0:
                return -1
            total = 0
            res = 0
            for i in range(n):
                total += r_gas[i]
                if total < 0:
                    total = 0
                    res = i+1
            return res