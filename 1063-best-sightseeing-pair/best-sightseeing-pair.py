class Solution:
    def maxScoreSightseeingPair(self, values: list[int]) -> int:
        best = values[0] + 0
        maxScore = 0

        for i in range(1, len(values)):
            maxScore = max(maxScore, best + values[i] - i)

            best = max(best, values[i] + i)

        return maxScore


