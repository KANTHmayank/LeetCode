class Solution:
    def digitSum(self, a):
        digSum = 0
        while a > 0:
            digSum += a % 10
            a = a // 10
        return digSum
    def countPairs(self, nums: list[int], d: int) -> int:
        n = len(nums)
        count = 0
        sums = [self.digitSum(x) for x in nums]

        f = {}
        for i in range(d,len(sums)):
            f[sums[i - d]] = f.get(sums[i - d], 0) + 1
            count += f.get(sums[i],0) 

        return count