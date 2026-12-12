class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        n=len(nums)
        return max(abs(nums[0]*nums[1]), abs(nums[n-1]*nums[n-2]), abs(nums[0]*nums[n-1]))*10**5