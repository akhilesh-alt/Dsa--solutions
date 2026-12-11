class Solution:
    def canMakeArithmeticProgression(self, arr: list[int]) -> bool:
        n=len(arr)
        arr.sort()
        for i in range(1,n-1):
            if(arr[i]-arr[i-1]!=arr[i+1]-arr[i]):
                return False
        return True

        