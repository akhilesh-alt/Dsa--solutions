class Solution:
    def sumOddLengthSubarrays(self, arr: list[int]) -> int:
        n=len(arr)
        s=0
        for i in range(n):
            for j in range(i,n):
                l=j-i+1
                if(l%2!=0):
                    s+=sum(arr[i:j+1])
        return s


        