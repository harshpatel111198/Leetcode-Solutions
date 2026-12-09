class Solution:
    def findMin(self, nums: list[int]) -> int:
        l,r = 0, len(nums) - 1
        mid = (r + l) // 2
        while l < r:
            if nums[l] < nums[r]:
                if nums[l] == nums[mid]:
                    break
                if nums[l] < nums[mid]:
                    r = mid 
                    mid = (r + l) // 2
                else:
                    l = mid + 1 
                    mid = (r + l) // 2 
            else:
                if nums[r] == nums[mid]:
                    break
                if nums[r] < nums[mid]:
                    l = mid + 1
                    mid =  (r + l)//2 
                else:
                    r = mid
                    mid =(r + l)//2 
        return nums[mid]