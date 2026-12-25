class Solution:
    def flipLights(self, n, presses):
        if presses == 0:
            return 1

        n = min(n, 6)
        ans = set()

        for mask in range(16):
            bits = bin(mask).count('1')

            if bits > presses:
                continue

            if (presses - bits) % 2 != 0:
                continue

            state = []

            for i in range(1, n + 1):
                bulb = 1

                if mask & 1:
                    bulb ^= 1
                if mask & 2 and i % 2 == 0:
                    bulb ^= 1
                if mask & 4 and i % 2 == 1:
                    bulb ^= 1
                if mask & 8 and i % 3 == 1:
                    bulb ^= 1

                state.append(bulb)

            ans.add(tuple(state))

        return len(ans)