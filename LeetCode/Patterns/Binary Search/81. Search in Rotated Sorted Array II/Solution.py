class Solution:
    def search(self, nums: list[int], target: int) -> bool:
        l = 0
        r = len(nums) - 1
        while l < r:
            mid = (l + r)//2

            if nums[mid] == target or nums[l] == target or nums[r] == target:
                return True
            if nums[mid] < target and nums[mid] <= nums[r]:
                r = mid
            else:
                l = mid + 1
        return False