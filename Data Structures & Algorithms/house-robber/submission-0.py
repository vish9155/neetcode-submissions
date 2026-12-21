class Solution:
    def rob(self, nums: List[int]) -> int:
        prev1=0
        prev2=0
        for money in nums:
            rob=money+prev2
            skip=prev1

            curr=max(rob,skip)
            prev2=prev1
            prev1=curr
        return  prev1    