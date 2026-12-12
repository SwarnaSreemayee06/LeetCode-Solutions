class Solution:
    def removeDuplicates(self, s: str) -> str:
        st=[]
        x=''
        for i in s:
            if st and st[-1]==i:
                st.append(i)
                st.pop()
                st.pop()
            else:
                st.append(i)
        return ''.join(st)


        