class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        low = 1
        high = max(piles)
        res = -1
        def hoursToEat(piles, mid):
            hr = 0
            for n in piles:
                hr = hr + n//mid
                if n % mid !=0:
                    hr += 1
            print(hr)
            return hr
        while low <= high:
            mid = (high + low)//2

            hour = hoursToEat(piles, mid)

            if hour > h:
                low = mid + 1
            else:
                res = mid
                high = mid - 1
        return res