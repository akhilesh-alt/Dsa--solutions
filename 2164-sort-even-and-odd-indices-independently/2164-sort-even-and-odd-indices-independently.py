class Solution:
    def sortEvenOdd(self, nums: list[int]) -> list[int]:
        n=len(nums)
        oa=[]
        ea=[]
        for i in range(n):
            if(i%2==0):
                ea.append(nums[i])
            else:
                oa.append(nums[i])
        res=[0]*n
        oa.sort(reverse=True)
        ea.sort()
        p1=0
        p2=0
        p=0
        while p<n:
            if(p%2==0):
                res[p]=ea[p1]
                p1+=1
            else:
                res[p]=oa[p2]
                p2+=1
            p+=1
        return res

        