class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        n = len(matrix)
        low = matrix[0][0]
        high = matrix[n-1][n-1]
        ans=-1

        def func(matrix,n,mid):
            row=n-1
            col=0
            c=0
            while row>=0 and col<n:
                if  matrix[row][col]<=mid:
                    c+= row+1
                    col+=1
                else:
                    row-=1
            return c


        while low <= high:
            mid = (low+high)//2
            c = func(matrix,n,mid)
            if c<k:
                low=mid+1
            else:
                ans=mid
                high=mid-1
        return ans