class Solution:
    def binary_search(self,arr,low,high,num):
        mid = (low+high)//2

        if low<=high:
            if arr[mid] == num:
                return 1
            elif arr[mid]>num:
                return self.binary_search(arr,low,mid-1,num)
            else:
                return self.binary_search(arr,mid+1,high,num)


    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        low = 0
        high = len(matrix)*len(matrix[0]) - 1
        ind = 0
        while low <= high:
            mid = (low + high)//2
            row = mid // len(matrix[0])
            col = mid % len(matrix[0])
            
            if matrix[row][col] == target:
                return True
            elif matrix[row][col] > target:
                high = mid - 1
            else:
                low = mid + 1
        return False    


        # while low<=high:
        #     mid = (low+high)//2
        #     if  target >= matrix[mid][0] and target <= matrix[mid][len(matrix[mid]) - 1]:
        #         return True if self.binary_search(matrix[mid],0,len(matrix[mid])-1,target) else False
                
        #     elif matrix[mid][0] < target:
        #         low = mid+1
        #     elif matrix[mid][0] > target:
        #         high = mid-1
            
        # return False 