class Solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        peak = -1
        low = 0
        high = len(arr) - 1
        while low <= high:
            mid = high - (high - low)//2

            # if arr[mid] > arr[mid-1] and arr[mid] > arr[mid+1]:
            #    return mid
            # elif arr[mid] < arr[mid-1]:
            #     high = mid - 1
            # elif arr[mid] > arr[mid-1] :
            #     low = mid + 1

            if arr[mid] < arr[mid+1]:
                low = mid + 1    
            else:
                peak = mid
                high = mid - 1
        
        return peak