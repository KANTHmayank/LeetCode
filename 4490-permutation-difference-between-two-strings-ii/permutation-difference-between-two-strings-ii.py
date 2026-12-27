class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        m = len(s)
        n = len(t)
        
        s_indices = defaultdict(list)
        t_indices = defaultdict(list)

        for i in range(m):
            s_indices[s[i]].append(i)

            t_indices[t[i]].append(i)

        ans = 0

        for char in s_indices:
            s_idx = s_indices[char]
            t_idx = t_indices[char]

            for i in range(len(s_idx)):
                ans += abs(s_idx[i] - t_idx[i])

        return ans
