class Solution:
    def trimMean(self, arr: list[int]) -> float:
        n=len(arr)
        arr.sort()
        noe=(5*n)//100
        s=0
        for i in range(noe,n-noe):
            s+=arr[i]
        return s/(n-2*noe)

        