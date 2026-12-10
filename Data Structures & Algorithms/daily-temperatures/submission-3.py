class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        res = [0 for _ in range(len(temperatures))]
        st = [] # the stack

        for i in range(len(temperatures)):
            # if current temp is warmer then the top of stack (indexed)
            while st and temperatures[i] > temperatures[st[-1]]:
                prevIdx = st.pop()
                res[prevIdx] = i - prevIdx
            st.append(i)
        
        return res
