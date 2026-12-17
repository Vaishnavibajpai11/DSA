class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:

        n = len(s)
        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            root_x = find(x)
            root_y = find(y)

            if root_x != root_y:
                parent[root_x] = root_y

        # Step 1: Connect indices that can be swapped
        for a, b in pairs:
            union(a, b)

        # Step 2: Group characters by connected component
        groups = {}

        for i in range(n):
            root = find(i)

            if root not in groups:
                groups[root] = []

            groups[root].append(s[i])

        # Step 3: Sort characters in each group
        for root in groups:
            groups[root].sort(reverse=True)

        # Step 4: Build the smallest string
        result = []

        for i in range(n):
            root = find(i)
            result.append(groups[root].pop())

        return ''.join(result)