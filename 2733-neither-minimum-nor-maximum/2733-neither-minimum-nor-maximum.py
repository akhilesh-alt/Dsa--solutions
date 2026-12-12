class Solution:
    def findNonMinOrMax(self, nums: List[int]) -> int:
        n=len(nums)
        nums.sort()
        if(n==2 or n==1):
            return -1
        return nums[1]
        
            
        