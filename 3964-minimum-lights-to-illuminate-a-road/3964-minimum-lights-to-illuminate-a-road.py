class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        d = [0] * (n+1)

        for i in range(n):
            if lights[i] > 0:
                l = max(0, i-lights[i])
                r = min(n-1, i+lights[i])

                d[l] += 1
                d[r+1] -= 1

        ill = [False] * n
        c = 0

        for i in range(n):
            c += d[i]
            ill[i] = c > 0

        ans = 0
        i = 0

        while i < n:
            if not ill[i]:
                ans += 1
                pos = min(i+1, n-1)
                r = min(n-1, pos+1)
                i = r+1
            else:
                i += 1

        return ans