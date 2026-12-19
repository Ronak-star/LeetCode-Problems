class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)
        curr_sum = 0
        min_avg_diff = float('inf')
        ans = -1

        for i in range(n):
            curr_sum += nums[i]

            left_part_average = curr_sum // (i + 1)
            right_part_average = 0

            if i != n - 1:
                right_part_average = (total_sum - curr_sum) // (n - i - 1)

            curr_difference = abs(left_part_average - right_part_average)

            if curr_difference < min_avg_diff:
                min_avg_diff = curr_difference
                ans = i

        return ans
