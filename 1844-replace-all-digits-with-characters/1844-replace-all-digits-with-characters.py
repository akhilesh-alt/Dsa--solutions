class Solution:
    def replaceDigits(self, s: str) -> str:
        n=len(s)
        res=[s[0]]

        for i in range(1,n,2):
            c=s[i-1]
            d=int(s[i])
            nc=chr(ord(c)+d)
            res.append(nc)

            if i+1<n:
                res.append(s[i+1])

        return "".join(res)