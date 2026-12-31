class TopVotedCandidate:

    def __init__(self, persons: list[int], times: list[int]):
        self.times = times
        leaders = []
        self.leaders = leaders
        counts = {}
        leader = -1
        maxVotes = 0

        for p in persons:
            counts[p] = counts.get(p,0) + 1
            if counts[p] >= maxVotes:
                maxVotes = counts[p]
                leader = p

            self.leaders.append(leader)


    def q(self, t: int) -> int:
        left = 0
        right = len(self.times) - 1
        ans = 0

        while left <= right:
            mid = (left + right)//2

            if self.times[mid] <= t:
                ans = mid
                left = mid + 1
            else:
                right = mid - 1

        return self.leaders[ans]

        


# Your TopVotedCandidate object will be instantiated and called as such:
# obj = TopVotedCandidate(persons, times)
# param_1 = obj.q(t)