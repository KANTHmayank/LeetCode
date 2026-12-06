class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        used = []
        res = []
        tmp = []
        n = len(nums)

        def banao(idx:int):
            if idx == n:
                # used.add(tmp[:])
                if tmp[:] not in res:
                    res.append(tmp[:])
                    return

            for i in range(len(nums)):
                if i in used:
                    continue                
                
                tmp.append(nums[i])
                used.append(i)
                banao(idx + 1)
                used.pop()
                tmp.pop()

        banao(0)
        return res