class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        p=[]
        st=""
        for i in range(len(words)):
            st+=words[i]
            p.append(st)
        if(s in p):
            return True
        return False
        