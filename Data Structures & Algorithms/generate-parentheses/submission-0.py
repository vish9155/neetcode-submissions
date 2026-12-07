class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        path=[]
        result=[]

        def backtrack(open_c,close_c):
            if len(path)==2*n:
                result.append("".join(path))
                return

            if open_c < n:
                path.append("(")
                backtrack(open_c+1,close_c)
                path.pop()
            if close_c < open_c:
                path.append(")")
                backtrack(open_c,close_c+1)
                path.pop()
        backtrack(0,0)
        return result            
                    