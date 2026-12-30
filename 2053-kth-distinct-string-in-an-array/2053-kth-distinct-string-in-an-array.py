class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        n=len(arr)
        freq={}
        for i in range(n):
            freq[arr[i]]=freq.get(arr[i],0)+1
        ls=[]
        ans=""
        c=0
        for i in range(n):
            if(freq[arr[i]]==1):
                c+=1
                if(c==k):
                    ans=arr[i]
                    break
        return ans



        