class Solution:
    def resultingString(self, s: str) -> str:
        st = []

        for ch in s:
            if st and (abs(ord(ch) - ord(st[-1])) == 1 or abs(ord(ch) - ord(st[-1])) == 25):
                st.pop()
            else:
                st.append(ch)

        return "".join(st)