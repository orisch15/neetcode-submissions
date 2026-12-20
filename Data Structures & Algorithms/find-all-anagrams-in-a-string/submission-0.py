from collections import Counter
class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        if len(p) > len(s):
            return []
        pDict = Counter(p)
        winDict = {}

        for i in range(len(p)):
            winDict[s[i]] = winDict.get(s[i], 0) + 1

        res = [0] if pDict == winDict else []
        l = 0
        for r in range(len(p), len(s)):
            winDict[s[r]] = winDict.get(s[r], 0) + 1
            winDict[s[l]] -= 1
            if winDict[s[l]] == 0:
                del winDict[s[l]]
            l += 1
            # O(26)
            if pDict == winDict:
                res.append(l)
                
        return res






