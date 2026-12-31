class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        n=len(edges)
        s=set()
        for i in range(n):
            ls=edges[i]
            if(ls[0] in s):
                return ls[0]
            if(ls[1] in s):
                return ls[1]
            s.add(ls[0])
            s.add(ls[1])
        return -1


        