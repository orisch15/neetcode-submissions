class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # sliding window
        count = {}
        r, l = 0, 0
        maxCharLen = 0
        cur = 0
        diff = 0
        res = 0

        for r in range(len(s)):
            count[s[r]] = count.get(s[r], 0) + 1
            if count[s[r]] > maxCharLen:
                maxCharLen = count[s[r]]
            diff = r - l + 1 - maxCharLen

            # window is not valid!!
            while diff > k:
                count[s[l]] -= 1
                maxCharLen = max(set(count.values()))
                l += 1
                diff = r - l + 1 - maxCharLen
            cur = r - l + 1
            res = max(res, cur)
        return res


            




        

        