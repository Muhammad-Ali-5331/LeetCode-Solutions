class Solution:
    def resultingString(self, s: str) -> str:
        st = []
        #alphs = [chr(ord('a')+i) for i in range(26)]
        for ch in s:
            if st:
                lst = st[-1]
                if abs(ord(ch)-ord(lst))==1 or (ch+lst in {'az','za'}): 
                    st.pop()
                    continue
            st.append(ch)
            

        return "".join(st)