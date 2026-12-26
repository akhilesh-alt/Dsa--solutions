class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        n=len(bulbs)
        s=set()
        for i in range(n):
            if(bulbs[i] in s):
                s.remove(bulbs[i])
            else:
                s.add(bulbs[i])
        ans=list(s)
        ans.sort()
        return ans

        