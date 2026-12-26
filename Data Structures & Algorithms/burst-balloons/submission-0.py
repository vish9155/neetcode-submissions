class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        arr=[1]+nums+[1]
        n=len(nums)
        dp=[[-1]*(n+2) for _ in range(n+2)]
        def solve(left,right):
            if left>right:
                return 0
            if dp[left][right]!=-1:
                return dp[left][right]    
            ans=0
            for k in range(left,right+1):
                coins=(arr[left-1]*
                arr[k]*
                arr[right+1]
                )
                leftcoin=solve(left,k-1)
                rightcoin=solve(k+1,right)
                ans=max(ans,coins+leftcoin+rightcoin)
            dp[left][right]=ans
            return ans
        return solve(1,n)    