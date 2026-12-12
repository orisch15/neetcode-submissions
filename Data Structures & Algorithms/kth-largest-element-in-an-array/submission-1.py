class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        k = len(nums) - k

        def quickSelect(l, r):
            # so pivot will be at the right end
            pivot = nums[r]
            p = l
            for i in range(l, r):
                # if smaller, replace with the nums[p] wich is the previos bigger number then pivot, so we'll move it 
                if nums[i] <= pivot:
                    nums[p], nums[i] = nums[i], nums[p]
                    p += 1
                # else we dont advance p at all
            #then move the pivot elemnt to its right place
            # wich is p!!
            nums[p], nums[r] = nums[r], nums[p]

            if p > k:
                return quickSelect(l, p - 1)
            elif p < k:
                return quickSelect(p + 1, r)
            else:
                return nums[p]

        return quickSelect(0, len(nums) - 1)


                    
