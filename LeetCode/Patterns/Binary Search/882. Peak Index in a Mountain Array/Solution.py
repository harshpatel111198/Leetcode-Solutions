class Solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        peak = 0
        low = 0
        high = len(arr) - 1
        while low <= high:
            mid = high - (high - low)//2

            if arr[mid] > arr[peak]:
                peak = mid
            high = mid - 1
        low = 0
        high = len(arr) - 1
        while low <= high:
            mid = low  + (high - low)//2

            if arr[mid] > arr[peak]:
                peak = mid
            low = mid + 1
        return peak