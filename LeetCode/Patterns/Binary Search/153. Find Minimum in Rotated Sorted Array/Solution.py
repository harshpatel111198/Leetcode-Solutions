class Solution:
    def findMin(self, nums: list[int]) -> int:
        l,r = 0, len(nums) - 1
        res = -1
        while l <= r:
            mid = (r + l)//2 
            if nums[mid] > nums[len(nums)-1]:
                l = mid + 1
            else:
                res = mid
                r = mid - 1 
        return nums[res]