class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        n = len(s)
        st = []
        res = []

        for i in range(n):
            if st and st[-1][0] == s[i]:
                st[-1][1] += 1
                if st[-1][1] == k:
                    st.pop()
                continue
                
            
                

            

            st.append([s[i],1])
            

        for a,b in st:
            res.append(a*b)

        return "".join(res)
        

            
