class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        ps=[0]*n
        ss=[0]*n
        ps[0]=nums[0]
        ss[n-1]=nums[n-1]
        for i in range(1,n):
            ps[i]=ps[i-1]+nums[i]
        for i in range(n-2,-1,-1):
            ss[i]=ss[i+1]+nums[i]
        mi=-1
        ans=float('inf')
        for i in range(n):
            l=ps[i]//(i+1)
            if(i==n-1):
                r=0
            else:
                r=ss[i+1]//(n-i-1)
            d=abs(l-r)
            if(d<ans):
                ans=d
                mi=i

        return mi
        

        