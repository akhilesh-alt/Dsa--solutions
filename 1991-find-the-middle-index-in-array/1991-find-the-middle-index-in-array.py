class Solution:
    def findMiddleIndex(self, nums: list[int]) -> int:
        n=len(nums)
        ps=[0]*n
        ps[0]=nums[0]
        ans=-1
        for i in range(1,n):
            ps[i]=ps[i-1]+nums[i]
        for i in range(n):
            if(i==0):
                ls=0
                rs=ps[n-1]-nums[i]
            else:
                ls=ps[i-1]
                rs=ps[n-1]-ps[i]
            if(ls==rs):
                ans=i
                break
        return ans
        