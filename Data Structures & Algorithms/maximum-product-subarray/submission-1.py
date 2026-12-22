class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        minPod=nums[0]
        maxPod=nums[0]
        ans=nums[0]
        for i in range(1,len(nums)):
            num=nums[i]
            tempmax=max(num,num*maxPod,num*minPod)
            tempmin=min(num,num*maxPod,num*minPod)
            minPod=tempmin
            maxPod=tempmax
            ans=max(ans,maxPod)
        return ans    