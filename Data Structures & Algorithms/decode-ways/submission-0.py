class Solution:
    def numDecodings(self, s: str) -> int:
       n=len(s)
       if n==0:
        return 0
       prev=0 if s[0]=="0" else 1
       prev1=1
        
       for i in range(2,n+1):
            curr=0
            if s[i-1]!="0":
                curr+=prev
            if 10<=int(s[i-2:i])<=26:
                curr+=prev1
            prev1=prev
            prev=curr
       return prev            