def solve(n,m,s1,s2,dp):
    if(n<0 or m<0):
        return 0
    if(dp[n][m]!=-1):
        return dp[n][m]
    if(s1[n]==s2[m]):
        dp[n][m]=solve(n-1,m-1,s1,s2,dp)+1
    else:
        dp[n][m]=max(solve(n-1,m,s1,s2,dp),solve(n,m-1,s1,s2,dp))
    return dp[n][m]
class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        n1=len(s)
        ls=list(s)
        ls.reverse()
        s2="".join(ls)
        m1=len(s2)
        dp=[[-1]*(m1+1) for _ in range(n1+1)]
        return solve(n1-1,m1-1,s,s2,dp)
        