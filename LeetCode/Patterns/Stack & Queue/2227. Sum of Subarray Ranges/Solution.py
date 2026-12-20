class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        total = 0
        for i in range(len(nums)):
            max_num = nums[i]
            min_num = nums[i]
            for j in range(i+1, len(nums)):
                max_num = max(max_num, nums[j])
                min_num = min(min_num, nums[j])
                total += max_num - min_num
        return total