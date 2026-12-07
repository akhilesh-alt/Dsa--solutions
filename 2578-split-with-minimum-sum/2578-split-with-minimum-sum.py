class Solution:
    def splitNum(self, num: int) -> int:
        nums=[]
        while num!=0:
            r=num%10
            nums.append(r)
            num=num//10
        nums.sort()
        n1=[]
        n2=[]
        for i in range(len(nums)):
            if(i%2==0):
                n1.append(nums[i])
            else:
                n2.append(nums[i])
        num1="".join(map(str,n1))
        num2="".join(map(str,n2))
        ans=int(num1)+int(num2)
        return ans


        