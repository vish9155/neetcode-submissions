from typing import List
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo={}

        def solve(remain):
            if remain==0:
                return 0
            if remain<0:
                return float("inf")    
            if remain in memo:
                return memo[remain]   
            ans=float("inf")   
            for coin in coins:
                ans=min(ans,1+solve(remain-coin))
            memo[remain]=ans
            return ans
        result=solve(amount)
        return -1 if result==float("inf") else result