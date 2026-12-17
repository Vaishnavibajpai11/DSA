
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        if n > m:
            return False

        prefix = [-1] * n
        suffix = [-1] * n

        # Match s from left to right
        j = 0
        for i in range(n):
            while j < m and s[i] != t[j]:
                j += 1

            if j == m:
                break

            prefix[i] = j
            j += 1

        # Already a subsequence
        if prefix[n - 1] != -1:
            return True

        # Match s from right to left
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1

            if j < 0:
                break

            suffix[i] = j
            j -= 1

        # Try replacing each character of s
        for i in range(n):
            left = -1 if i == 0 else prefix[i - 1]
            right = m if i == n - 1 else suffix[i + 1]

            # Ensure the remaining prefix and suffix can be matched
            if (i == 0 or left != -1) and \
               (i == n - 1 or right != -1) and \
               left + 1 < right:
                return True

        return False
