class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        seen = set()

        for mask in range(16):
            count = bin(mask).count('1')

            if count > presses:
                continue

            if (presses - count) % 2 != 0:
                continue

            bulbs = []

            for i in range(1, min(n, 6) + 1):
                on = 1

                # Button 1: Flip all bulbs
                if mask & 1:
                    on ^= 1

                # Button 2: Flip even bulbs
                if mask & 2 and i % 2 == 0:
                    on ^= 1

                # Button 3: Flip odd bulbs
                if mask & 4 and i % 2 == 1:
                    on ^= 1

                # Button 4: Flip bulbs 1, 4, 7, 10, ...
                if mask & 8 and (i - 1) % 3 == 0:
                    on ^= 1

                bulbs.append(on)

            seen.add(tuple(bulbs))

        return len(seen)
