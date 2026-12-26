class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        dp={}
        def solve(i,j):
            if j==len(p):
                return i==len(s)
            if (i,j) in dp:
                return dp[(i,j)] 
            match=(
                i<len(s) and (s[i]==p[j] or p[j]==".")
            )      
            if j+1 < len(p) and p[j+1]=="*":
                skip=solve(i,j+2)
                take = match and solve(i+1,j)
                dp[(i,j)]=skip or take
            else:
                dp[(i,j)]=match and solve(i+1,j+1)    
            return dp[(i,j)]       
        return solve(0,0)