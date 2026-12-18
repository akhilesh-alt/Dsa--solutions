class Solution:
    def maximum69Number (self, num: int) -> int:
        nums=[]
        while num!=0:
            r=num%10
            nums.append(r)
            num=num//10
        nums.reverse()
        for i in range(len(nums)):
            if(nums[i]==6):
                nums[i]=9
                break
        return int("".join(map(str,nums)))

        