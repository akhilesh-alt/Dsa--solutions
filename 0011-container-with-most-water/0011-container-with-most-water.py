class Solution:
    def maxArea(self, height: list[int]) -> int:
        n=len(height)
        ans=0
        i=0
        j=n-1
        while i<j:
            l=min(height[i],height[j])
            w=l*(j-i)
            ans=max(ans,w)
            if(height[i]<height[j]):
                i+=1
            else:
                j-=1
        return ans
        