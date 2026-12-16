class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n=len(nums)
        ps=[0]*n
        ss=[0]*n
        ps[0]=1
        for i in range(1,n):
            if(nums[i]>=nums[i-1]):
                ps[i]=ps[i-1]+1
            else:
                ps[i]=1
        ss[n-1]=1
        for i in range(n-2,-1,-1):
            if(nums[i]<=nums[i+1]):
                ss[i]=ss[i+1]+1
            else:
                ss[i]=1
        ans=max(max(ps),max(ss))
        if(n>1):
            ans=max(ans,1+ss[1])
            ans=max(ans,ps[n-2]+1)
        for i in range(1,n-1):
            ans = max(ans, ps[i-1] + 1)
            ans = max(ans, ss[i+1] + 1)
            if(nums[i-1]<=nums[i+1]):
                ans=max(ans,ps[i-1]+1+ss[i+1])
        return ans

        

        