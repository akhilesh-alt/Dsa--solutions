class Solution:
    def arraySign(self, nums: list[int]) -> int:
        if(0 in nums):
            return 0
        p=1
        for i in range(len(nums)):
            p*=nums[i]
        if(p<0):
            return -1
        return 1
        