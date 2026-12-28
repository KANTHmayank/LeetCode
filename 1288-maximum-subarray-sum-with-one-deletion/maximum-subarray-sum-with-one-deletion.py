class Solution:
    def maximumSum(self, arr: list[int]) -> int:
        n = len(arr)
        # ans1 = arr[0]
        # ans2 = arr[0]
        # v1 = arr[0]
        # v2 = arr[0]

        dp = [[-1]*2 for i in range(n)]

        def solve(i,used):
            
            if i == 0:
                if used:
                    dp[i][used] =  float('-inf')  # Invalid Case
                    return dp[i][used]                
                else:
                    dp[i][used] =  arr[0]
                    return dp[i][used]
            
            if dp[i][used] != -1:
                return dp[i][used]

            if used:
                v1 = solve(i-1, True) + arr[i]
                v2 = solve(i-1, False)
                dp[i][used] =  max(v1, v2)
                return dp[i][used]
            
            else:
                v3 = solve(i-1, False) + arr[i]
                v4 = arr[i]

                dp[i][used] =  max(v3, v4)
                return dp[i][used]
            
            

        ans = float('-inf')
        for i in range(n):
            ans = max(ans, solve(i, True), solve(i, False))
        return ans