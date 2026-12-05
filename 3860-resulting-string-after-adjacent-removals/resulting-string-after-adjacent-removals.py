class Solution:
    def resultingString(self, s: str) -> str:
        st=[]
        if len(s)<2:
            return s
        for i in range(len(s)):
            if len(st)!=0 and (abs(ord(st[-1])-ord(s[i]))==1 or(abs(ord(st[-1]) - ord(s[i]))==25)):
                st.pop()
            else:
                st.append(s[i])
        return "".join(st)