class Solution:
    def hIndex(self, citations: list[int]) -> int:
        low = citations[0]
        high = len(citations)
        res = 0
        if high == 1:
            return 1
        def isPossible(citation, mid):
            total = 0
            for i in citation:
                if i >= mid:
                    total += 1
            print(total)
            if total >= mid:
                return True
            else:
                return False

        while low <= high:
            mid = (low+high)//2

            if isPossible(citations, mid):
                res = mid
                low = mid + 1
            else:
                high = mid - 1
        return res