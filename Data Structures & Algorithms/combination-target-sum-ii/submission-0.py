class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        candidates.sort()
        res = []
        def combSum(i, cur, target):
            if target == 0:
                res.append(cur.copy())
                return
            if target < 0 or i >= len(candidates):
                return
            
            # 1- not taking 2. so no other combination will contain it
            k = 0
            while (i + k) < len(candidates) and candidates[i + k] == candidates[i]:
                k += 1
            combSum(i + k, cur, target)

            # 2- taking 2. like Combination Sum I
            cur.append(candidates[i])
            combSum(i + 1, cur, target - candidates[i])
            cur.pop()
        combSum(0, [], target)
        return res


            


        