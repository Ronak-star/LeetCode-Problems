class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0

        for left in range(n):
            min_val = nums[left]
            max_val = nums[left]

            for right in range(left, n):
                min_val = min(min_val, nums[right])
                max_val = max(max_val, nums[right])
                ans += max_val - min_val
        
        return ans