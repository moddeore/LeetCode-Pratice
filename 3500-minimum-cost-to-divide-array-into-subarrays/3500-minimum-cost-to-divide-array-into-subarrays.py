
class Solution:
    def minimumCost(self, nums, cost, k):
        from collections import deque

        n = len(nums)

        P = [0] * (n + 1)
        C = [0] * (n + 1)

        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]

        total = C[n]
        dp = [0] * (n + 1)

        # Each line is (slope, intercept)
        hull = deque()

        def add(m, b):
            while len(hull) >= 2:
                m1, b1 = hull[-2]
                m2, b2 = hull[-1]

                if (b2 - b1) * (m2 - m) >= (b - b2) * (m1 - m2):
                    hull.pop()
                else:
                    break

            hull.append((m, b))

        def query(x):
            while len(hull) >= 2:
                m1, b1 = hull[0]
                m2, b2 = hull[1]

                if m1 * x + b1 >= m2 * x + b2:
                    hull.popleft()
                else:
                    break

            m, b = hull[0]
            return m * x + b

        add(0, 0)

        for i in range(1, n + 1):
            dp[i] = (
                P[i] * C[i]
                + k * total
                + query(P[i])
            )

            add(-C[i], dp[i] - k * C[i])

        return dp[n]
