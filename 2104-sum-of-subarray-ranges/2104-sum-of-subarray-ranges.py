class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            l = float("-inf")
            s = float("inf")

            for j in range(i, n):
                l = max(l, nums[j])
                s = min(s, nums[j])
                ans += l - s
        return ans