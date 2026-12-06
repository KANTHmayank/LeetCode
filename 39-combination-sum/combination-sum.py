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
            
            if sumComb > target:
                return

            
            tmp.append(candidates[idx])
                
            check(idx, sumComb + candidates[idx])
            tmp.pop()

            check(idx + 1, sumComb)

        check(0, 0)
        return res

