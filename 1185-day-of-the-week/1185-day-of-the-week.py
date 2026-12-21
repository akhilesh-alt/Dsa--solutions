
class Solution:
    def dayOfTheWeek(self, day: int, month: int, year: int) -> str:
        answer = ["Sunday", "Monday", "Tuesday", "Wednesday",
                  "Thursday", "Friday", "Saturday"]

        monthdays = [3, 0, 3, 2, 3, 2, 3, 3, 2, 3, 2, 3]
        ans = 1
        ry = year - 1
        lp = ry // 4 - ry // 100 + ry // 400
        nlp = ry - lp

        ans += lp * 2 + nlp
        for i in range(month - 1):
            ans += monthdays[i]
        if month > 2 and (year % 400 == 0 or
                          (year % 4 == 0 and year % 100 != 0)):
            ans += 1
        ans += day - 1

        return answer[ans % 7]
