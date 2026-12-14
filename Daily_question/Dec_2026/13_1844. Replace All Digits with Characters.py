class Solution:
    def replaceDigits(self, s: str) -> str:
        if len(s) <=1 :
            return s
        lst = list(s)
        for i in range(1,len(s),2):
            ch = lst[i-1]
            lst[i] = chr(ord(ch) + int(lst[i]))
        
        return "".join(lst)