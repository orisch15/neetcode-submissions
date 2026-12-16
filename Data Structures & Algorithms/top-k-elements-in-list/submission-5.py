class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # a number can apear at most n times
        # we will do bucket sort (kinde of)
        counter = {}
        for n in nums:
            counter[n] = counter.get(n, 0) + 1

        buckets = [[] for _ in range(len(nums) + 1)]

        for key in counter:
            buckets[counter[key]].append(key)
        res = []
        i = len(nums)
        while len(res) < k:
            for n in buckets[i]:
                res.append(n)
            i -= 1
    
        return res