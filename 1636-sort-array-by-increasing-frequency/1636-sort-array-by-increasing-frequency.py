class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        freq={}
        n=len(nums)
        for i in range(n):
            freq[nums[i]]=freq.get(nums[i],0)+1
        nums.sort(key=lambda x:(freq[x],-x))
        return nums
        
        
        