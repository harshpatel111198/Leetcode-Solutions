class Solution:
    def search(self, nums: list[int], target: int) -> bool:
        l = 0
        r = len(nums) - 1
        while l < r:
            mid = (l + r)//2

            if nums[mid] == target:
                return True
            
            if target >= nums[r]:
                r = mid
            else:
                l = mid + 1
        return False