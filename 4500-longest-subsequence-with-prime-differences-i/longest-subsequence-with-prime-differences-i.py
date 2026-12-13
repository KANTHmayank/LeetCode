class Solution:
    def isPrime(self, a, b):
        case1 = b-a > 1
        case2 = True
        for i in range(2, b - a):
            if (b - a) % i == 0:
                case2 =False
        return case1 and case2
            
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 1
        for i in range(n - 2):
            count =1
            k = i
            for j in range(i + 2, n):
                if self.isPrime(k, j):
                    count += 1
                    ans = max(ans, count)
                    k = j
                    
        return ans