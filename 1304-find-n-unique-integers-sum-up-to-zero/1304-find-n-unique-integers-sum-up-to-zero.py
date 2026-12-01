class Solution:
    def sumZero(self, n: int) -> list[int]:
        a=[]
        i=1
        if(n%2!=0):
            a.append(0)
        while len(a)!=n:
            a.append(i)
            a.append(-i)
            i+=1
        return a


        