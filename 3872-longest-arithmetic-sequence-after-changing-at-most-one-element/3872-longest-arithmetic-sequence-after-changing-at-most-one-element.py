
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        left = [1] + [2] * (n - 1)
        right = [2] * (n - 1) + [1]

        # Longest arithmetic subarray ending at each index
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1

        # Longest arithmetic subarray starting at each index
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1

        # Replace first or last element
        ans = max(left[n - 2], right[1]) + 1

        # Try replacing every middle element
        for i in range(1, n - 1):
            best = max(left[i - 1], right[i + 1]) + 1

            # Try connecting both sides through nums[i]
            diff, rem = divmod(nums[i + 1] - nums[i - 1], 2)

            if rem == 0:
                l = 1
                r = 1

                if i > 1 and nums[i - 1] - nums[i - 2] == diff:
                    l = left[i - 1]

                if i + 2 < n and nums[i + 2] - nums[i + 1] == diff:
                    r = right[i + 1]

                best = max(best, l + r + 1)

            ans = max(ans, best)

        return ans
