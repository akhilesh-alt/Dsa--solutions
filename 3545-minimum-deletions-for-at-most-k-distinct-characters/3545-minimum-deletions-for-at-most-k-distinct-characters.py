class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        f=[0]*26
        for ch in s:
            f[ord(ch)-ord('a')]+=1
        f=[x for x in f if x>0]
        f.sort()
        sett=set(s)
        d=len(sett)-k
        ans=0
        if(d<=0):
            return 0
        else:
            for i in range(d):
                ans+=f[i]
        return ans


        