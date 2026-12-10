class Solution:
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        if len(bloomDay) < m*k:
            return -1
        res = -1
        low = 1
        high = max(bloomDay)

        def isPossibleBouquests(bloomDay,m ,k, mid):
            total = 0
            flowers = 0

            for d in bloomDay:
                if d <= mid:
                    flowers += 1
                    if  flowers == k:
                        total += 1
                        flowers = 0
                else:
                    flowers = 0
                if total == m:
                    return True
            return False


        while low <= high:
            mid = low + (high - low)//2

            if not isPossibleBouquests(bloomDay,m ,k, mid):
                low = mid + 1
            else:
                res = mid
                high = mid - 1
        return res