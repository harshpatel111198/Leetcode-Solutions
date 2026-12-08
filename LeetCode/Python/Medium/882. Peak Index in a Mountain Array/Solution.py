class Solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        peak = 0
        low = 0
        high = len(arr) - 1
        while low <= high:
            mid = high - (high - low)//2

            if arr[mid] > arr[mid-1] and arr[mid] > arr[mid+1]:
                peak = mid
                break
            elif arr[mid] < arr[mid-1]:
                high = mid - 1
            elif arr[mid] > arr[mid-1] :
                low = mid + 1
        low = 0
        high = len(arr) - 1
        return peak
        # while low <= high:
        #     mid = low  + (high - low)//2

        #     if arr[mid] > arr[peak]:
        #         peak = mid
        #     low = mid + 1
        return peak