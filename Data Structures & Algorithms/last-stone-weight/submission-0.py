import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        

        stones=[-stone for stone in stones]

        heapq.heapify(stones)

        while len(stones)>1:
            first=-heapq.heappop(stones)
            sec=-heapq.heappop(stones)

            if first!=sec:
                remaining=first-sec
                heapq.heappush(stones,-remaining)
        if stones:
            return -stones[0]
        return 0
                    