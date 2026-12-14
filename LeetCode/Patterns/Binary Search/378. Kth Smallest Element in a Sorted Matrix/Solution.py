class Solution:
    def kthSmallest(self, matrix: List[List[int]], k: int) -> int:
        l = sorted([j for i in matrix for j in i])
        return l[k-1]