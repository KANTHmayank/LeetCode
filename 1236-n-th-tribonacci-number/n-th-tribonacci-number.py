class Solution:
    @cache
    def tribonacci(self, n: int) -> int:
        
        if n == 0:
            return 0
        if n == 2 or n==1:
            return 1

        # return self.tribonacci(n-1) + self.tribonacci(n-2) + self.tribonacci(n-3)

        prev2 = 0
        prev1 = 1
        prev = 1
        for i in range(3, n+1):
            curr = prev2 + prev1 + prev
            prev2 = prev1
            prev1 = prev
            prev = curr
        return prev
        