class Solution:
    def findNonMinOrMax(self, nums: List[int]) -> int:
        n=len(nums)
        maxi=max(nums)
        mini=min(nums)
        if(n==2 or n==1):
            return -1
        ans=-1
        for x in nums:
            if(x!=maxi and x!=mini):
                ans=x
                break
        return ans
        
        
            
        