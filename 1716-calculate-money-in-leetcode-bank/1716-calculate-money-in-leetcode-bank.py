class Solution:
    def totalMoney(self, n: int) -> int:
        total = 0
        week = 1
        day = 0

        for i in range(n):
            total += week + day
            day += 1

            if day == 7:
                day = 0
                week += 1

        return total