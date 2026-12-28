
class Solution:
    def minLights(self, lights):
        n = len(lights)
        intervals = []

        # Get coverage intervals of existing bulbs
        for i in range(n):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i])
                intervals.append((left, right))

        # Sort intervals
        intervals.sort()

        # Merge overlapping intervals
        merged = []

        for left, right in intervals:
            if not merged or left > merged[-1][1] + 1:
                merged.append([left, right])
            else:
                merged[-1][1] = max(merged[-1][1], right)

        ans = 0
        pos = 0
        idx = 0

        while pos < n:
            # Skip already illuminated positions
            if idx < len(merged) and merged[idx][0] <= pos:
                pos = merged[idx][1] + 1
                idx += 1
            else:
                # Install a bulb at pos + 1
                ans += 1
                pos += 3

        return ans
