class Solution:
    def maximumCandies(self, candies: list[int], k: int) -> int:
        
        def possible(candies, k, mid):
            cnt = 0
            for i in candies:
                cnt += i//mid
            return cnt >= k
        sum_ = sum(candies)
        low = 1
        high = sum_//k
        ans = 0
        while low <= high:
            mid = low + (high-low)//2
            if possible(candies, k , mid):
                ans = mid
                low = mid + 1
            else:
                high = mid - 1
        return ans