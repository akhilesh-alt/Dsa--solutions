class Solution:
    def absDifference(self, nums: List[int], k: int) -> int:
        n=len(nums)
        nums.sort()
        fk=0
        for i in range(k):
            fk+=nums[i]
        lk=0
        for i in range(n-k,n):
            lk+=nums[i]
        return abs(lk-fk)

        