class Solution:
    def secondHighest(self, s: str) -> int:
        n=len(s)
        num=set()
        for i in range(n):
            if (65 <= ord(s[i]) <= 90 or 97 <= ord(s[i]) <= 122):
                continue
            else:
                num.add(int(s[i]))
        ls=list(num)
        ls.sort()
        if(len(ls)<2):
            return -1
        return ls[-2]
        

        