class Solution:
    def rob(self, nums: List[int]) -> int:
        n=len(nums)
        if n==1:
            return nums[0]
       
        def solve(arr):
            prev1=0
            prev2=0
            for money in arr:
                rob=prev2+money
                skip=prev1
                curr=max(rob,skip)
                prev2=prev1
                prev1=curr
            return prev1
        case1=solve(nums[:-1])
        case2=solve(nums[1:])
        return max(case1,case2)            