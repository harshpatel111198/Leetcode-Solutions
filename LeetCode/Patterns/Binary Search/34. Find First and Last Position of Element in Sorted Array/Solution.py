class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        low = 0
        high = len(nums) - 1
        res1 = -1 
        res2 = -1
        while low <= high:
                mid = (low + high)//2

                if nums[mid] < target:
                    low = mid + 1
                elif nums[mid] > target:
                    high = mid - 1
                else: 
                    res1 = mid
                    high = mid - 1
        # low = res[0]
        low = 0
        high = len(nums) - 1
        while low <= high:
                mid = (low + high)//2

                if nums[mid] < target:
                    low = mid + 1
                elif nums[mid] > target:
                    high = mid - 1
                else:
                    res2 = mid
                  
                    low = mid + 1


        return [res1,res2]
