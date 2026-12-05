class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()

        path=[]
        result=[]

        def backtrack(index,total):
            if total==target:
                result.append(path.copy())
                return
            if total>target:
                return

            for i in range(index,len(candidates)):
                if i>index and candidates[i] == candidates[i-1]:
                    continue
                path.append(candidates[i])
                backtrack(i+1,total+candidates[i])
                path.pop()
        backtrack(0,0)
        return result
