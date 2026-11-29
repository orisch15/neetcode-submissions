class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        
        fast, slow = 0, 0
        fast = nums[nums[fast]]
        slow = nums[slow]

        while fast != slow:
            fast = nums[nums[fast]]
            slow = nums[slow]
            
        det = 0
        while det != slow:
            det = nums[det]
            slow = nums[slow]

        return det 