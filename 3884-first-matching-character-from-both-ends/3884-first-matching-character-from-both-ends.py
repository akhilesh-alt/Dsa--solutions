class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n=len(s)
        ans=-1
        for i in range(n):
            if(s[i]==s[n-i-1]):
                ans=i
                break
        return ans
        


        
        