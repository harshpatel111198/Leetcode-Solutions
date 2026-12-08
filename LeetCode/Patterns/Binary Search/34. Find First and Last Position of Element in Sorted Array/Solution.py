class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:

        def binarySearch(nums, target, is_left):
            low = 0
            high = len(nums) - 1
            idx = -1 
            while low <= high:
                    mid = (low + high)//2

                    if nums[mid] < target:
                        low = mid + 1
                    elif nums[mid] > target:
                        high = mid - 1
                    else: 
                        idx = mid
                        if is_left:
                            high = mid - 1
                        else:
                            low = mid + 1
        # low = res[0]
            return idx
        left = binarySearch(nums, target, True)
        right = binarySearch(nums, target, False)
        return [left, right]
