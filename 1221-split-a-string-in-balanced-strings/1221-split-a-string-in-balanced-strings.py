class Solution:
    def balancedStringSplit(self, s: str) -> int:
        n=len(s)
        ans=0
        b=0
        for i in range(n):
            if(s[i]=="L"):
                b+=1
            else:
                b-=1
            if(b==0):
                ans+=1
        return ans
        