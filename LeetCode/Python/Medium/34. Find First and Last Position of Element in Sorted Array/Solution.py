class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        low = 0
        high = len(nums) - 1
        res = []
        while low <= high:
                mid = (low + high)//2

                if nums[mid] == target:
                    i = mid
                    while i > -1 and nums[i-1] == target:
                        i = i - 1
                    res.append(i)
                    i = mid
                    while i < len(nums) and nums[i+1] == target:
                        i = i + 1
                    res.append(i)
                    break
                if nums[mid] < target:
                    low = mid + 1
                else:
                    high = mid - 1
        if len(res) != 0:
            return res
        else:
            return [-1,-1]
