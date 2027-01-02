class Solution:
    def minimumCardPickup(self, cards: list[int]) -> int:
        f = {}
        ans = float('inf')

        for i in range(len(cards)):
            if cards[i] in f:
                ans = min(ans, i - f[cards[i]] + 1)

            f[cards[i]] = i

        return ans if ans != float('inf') else -1