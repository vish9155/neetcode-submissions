class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
       memo={}
       words=set(wordDict)
       def solve(start):
        if start==len(s):
            return True
        if start in memo:
            return memo[start]
        for end in range(start+1,len(s)+1):
            word=s[start:end]
            if word in words:
                if solve(end):
                    memo[start]=True
                    return True
        memo[start]=False
        return False
       return solve(0)            
