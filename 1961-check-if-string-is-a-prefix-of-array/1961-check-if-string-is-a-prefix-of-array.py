class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        flag=False
        x=''
        if s.startswith(words[0]):
            for i in words:
                x+=i 
                if x not in s and len(x)>len(s):
                    flag=False
                    break
                elif x==s:
                    flag=True 
                    break
        return flag


        