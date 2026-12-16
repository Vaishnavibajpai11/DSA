
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        left = [1] * n
        right = [1] * n

        # Calculate non-decreasing lengths from left to right
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        # Calculate non-decreasing lengths from right to left
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = min(n, max(left) + 1)

        # Try replacing each element
        for i in range(1, n - 1):
            if nums[i - 1] <= nums[i + 1]:
                length = left[i - 1] + 1 + right[i + 1]
                ans = max(ans, length)

        return ans
