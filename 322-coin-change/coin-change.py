class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        memo = {}
        n = len(coins)
        
        @cache
        def solve(idx:int, balance:int):
            if balance == 0:
                return 0
            if idx == n or balance <= 0:
                return float('inf')

            # if (idx,balance) in memo:
            #     return memo[(idx, balance)]

            pick = 1 + solve(idx, balance - coins[idx])
            notPick = solve(idx + 1, balance)

            # memo[(idx, balance)] = min(pick, notPick)

            return min(pick, notPick)

        ans = solve(0, amount)
        return ans if ans != float('inf') else -1
