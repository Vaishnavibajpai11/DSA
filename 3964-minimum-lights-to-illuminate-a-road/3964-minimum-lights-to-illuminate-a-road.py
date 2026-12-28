
class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)

        diff = [0] * (n + 1)

        # Step 1: Mark coverage of existing bulbs
        for i in range(n):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i])

                diff[left] += 1
                diff[right + 1] -= 1

        # Step 2: Calculate which positions are already visible
        visible = [False] * n
        coverage = 0

        for i in range(n):
            coverage += diff[i]
            visible[i] = coverage > 0

        # Step 3: Greedily install additional bulbs
        count = 0
        i = 0

        while i < n:
            if visible[i]:
                i += 1
            else:
                count += 1

                # Install bulb at i + 1 (or n - 1)
                # It covers positions i through i + 2
                i = min(i + 3, n)

        return count
