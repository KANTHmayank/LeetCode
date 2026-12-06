class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        res = []
        tmp = []
        n = len(candidates)

        def check(idx:int, sumComb:int):
            if sumComb == target:
                res.append(tmp[:])
                return
            if idx == n:
                
                return

            check(idx + 1, sumComb)

            if (sumComb + candidates[idx] <= target):
                tmp.append(candidates[idx])
                check(idx, sumComb + candidates[idx])
                tmp.pop()


        check(0, 0)
        return res

