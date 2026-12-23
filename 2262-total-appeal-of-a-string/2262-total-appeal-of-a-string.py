class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last_seen = [-1] * 26
        total = 0

        for i in range(n):
            index = ord(s[i]) - ord('a')

            prev = last_seen[index]

            contribution = (i - prev) * (n - i)

            total += contribution

            last_seen[index] = i

        return total
