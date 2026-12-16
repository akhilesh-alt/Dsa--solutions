class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        n=len(nums)
        freq=[0]*101
        for x in nums:
                freq[x]+=1
        ans=[]
        r=n
        while r>0:
            for i in range(0,101):
                if(freq[i]!=0):
                    ans.append(i)
                    freq[i]-=1
                    r-=1
        return ans

        