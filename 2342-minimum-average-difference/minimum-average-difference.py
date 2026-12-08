class Solution:
    def minimumAverageDifference(self, nums):
        n = len(nums)
        total = sum(nums)
        left_sum = 0
        ans = 0
        min_diff = float('inf')

        for i in range(n):
            left_sum += nums[i]
            left_avg = left_sum // (i + 1)

            if i == n - 1:
                right_avg = 0  # last pe right me kuch nahi hai
            else:
                right_avg = (total - left_sum) // (n - i - 1)

            diff = abs(left_avg - right_avg)
            if diff < min_diff:
                min_diff = diff
                ans = i
        return ans