class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        def reverse(arr, left, right):
            # takes the literal index
            l, r = left, right
            while l < r:
                arr[l], arr[r] = arr[r], arr[l]
                l += 1
                r -= 1
            return arr
        
        
        k = k % len(nums)
        if k == 0:
            return nums
        
        # first reverse all of the 
        nums = reverse(nums, 0, len(nums) - 1)

        # then, reverse the part until k, and the part after k to
        # restore the original internal order
        nums = reverse(nums, 0, k - 1)
        nums = reverse(nums, k, len(nums) - 1)
        




        