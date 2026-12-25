class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        if presses == 0:
            return 1

        n = min(n, 6)
        states = set()

        for i in range(16):
            a = (i >> 0) & 1
            b = (i >> 1) & 1
            c = (i >> 2) & 1
            d = (i >> 3) & 1

            if a + b + c + d > presses:
                continue

            if (presses - (a + b + c + d)) % 2 != 0:
                continue

            state = []

            for j in range(1, n + 1):
                on = 1

                if a:
                    on ^= 1
                if b and j % 2 == 0:
                    on ^= 1
                if c and j % 2 == 1:
                    on ^= 1
                if d and j % 3 == 1:
                    on ^= 1

                state.append(on)

            states.add(tuple(state))

        return len(states)