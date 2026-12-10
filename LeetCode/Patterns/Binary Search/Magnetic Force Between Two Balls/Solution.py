class Solution:
    def maxDistance(self, position: list[int], m: int) -> int:
        low = 1
        position = sorted(position)
        high = position[len(position) - 1] - position[0]
        print(position)
        res = -1
        def isPossible(position, m, mid):
            total = 1
            prev = position[0]
            for n in position[1:]:
                dist = abs(n - prev)
                if dist < mid:
                    continue
                total += 1
                prev = n
            if total >= m:
                return True
            return False
            
        while low <= high:
            mid = low + (high - low)//2

            if not isPossible(position, m, mid):
                high = mid - 1
            else:
                res = mid
                low = mid + 1
        return res