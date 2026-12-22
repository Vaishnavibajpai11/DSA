from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = Counter(s)

        frequencies = sorted(freq.values())

        deletions = 0
        remove = len(frequencies) - k

        for i in range(remove):
            deletions += frequencies[i]

        return deletions
