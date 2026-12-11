class Solution:
    def average(self, salary: list[int]) -> float:
        n=len(salary)
        mini=min(salary)
        maxi=max(salary)
        ts=0
        for i in range(n):
            ts+=salary[i]
        ts=ts-(mini+maxi)
        return ts/(n-2)
        
        