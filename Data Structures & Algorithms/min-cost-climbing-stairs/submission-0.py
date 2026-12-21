class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        prev=0
        prev1=0
        for i in range(2,len(cost)+1):
            curr=min(prev+cost[i-1],prev1+cost[i-2])
            prev1=prev
            prev=curr
        return prev    