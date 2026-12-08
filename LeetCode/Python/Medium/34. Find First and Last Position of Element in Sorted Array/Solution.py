class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        low = 0
        high = len(nums) - 1
        res = [-1, -1]
        while low <= high:
                mid = (low + high)//2

                if nums[mid] < target:
                    low = mid + 1
                elif nums[mid] > target:
                    high = mid - 1
                else:
                    if res[0] == -1: 
                        res[0] = mid
                    else:
                        res[1] = mid
                    high = mid - 1
        while low <= high:
                mid = (low + high)//2

                if nums[mid] < target:
                    low = mid + 1
                elif nums[mid] > target:
                    high = mid - 1
                else:
                    if res[-1] == - 1:
                        res[-1] = mid
                    else:
                        res[0] = mid
                    low = mid + 1


        return sorted(res)
