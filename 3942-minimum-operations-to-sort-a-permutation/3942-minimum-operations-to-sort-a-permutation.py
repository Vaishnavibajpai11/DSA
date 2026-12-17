class Solution:
    def minOperations(self, nums: List[int]) -> int:
        n = len(nums)
        target = list(range(n))

        def rotation_cost(arr, extra):
            k = arr.index(0)

            for i in range(n):
                if arr[(k + i) % n] != i:
                    return -1

            return min(k, (n - k) % n) + extra

        # Case 1: No reversal, or two reversals
        same = rotation_cost(nums, 0)
        if same != -1:
            k = nums.index(0)
            same = min(k, (n - k) % n + 2)

        # Case 2: One reversal
        reversed_nums = nums[::-1]
        opposite = rotation_cost(reversed_nums, 1)

        if same == -1:
            return opposite
        if opposite == -1:
            return same

        return min(same, opposite)