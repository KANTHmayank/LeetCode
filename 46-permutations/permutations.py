class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        res = []
        tmp = []
        n = len(nums)

        def make(idx:int):
            if idx == n:
                res.append(tmp[:])
                return

            for i in nums:
                if i in tmp:
                    continue
                tmp.append(i)
                # nums.remove(nums[])
                make(idx + 1)
                tmp.pop()

        make(0)
        return res
