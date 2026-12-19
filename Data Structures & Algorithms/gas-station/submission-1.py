class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        totalCost=0
        totalGas=0
        tank=0
        start=0
        for i in range(len(gas)):
            totalGas+=gas[i]
            totalCost+=cost[i]

            tank+=gas[i]-cost[i]
            if tank < 0:
                start=i+1
                tank=0
        if totalGas < totalCost:
            return -1
        return start           