class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        low = 0
        high = len(nums) - 1
        while low <= high:
            mid = low + (high - low) // 2

            if mid < len(nums) - 1 and nums[mid] < nums[mid + 1]:
                low = mid + 1
            else:
                high = mid - 1
        return low