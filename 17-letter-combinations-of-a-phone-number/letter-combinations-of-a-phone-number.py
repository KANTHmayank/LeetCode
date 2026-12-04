class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        f = {}
        f["2"] = "abc"
        f["3"] = "def"
        f["4"] = "ghi"
        f["5"] = "jkl"
        f["6"] = "mno"
        f["7"] = "pqrs"
        f["8"] = "tuv"
        f["9"] = "wxyz"
        tmp = []
        res = []
        def generate(digits, i):
            if i == len(digits):
                res.append(''.join(tmp))
                return
            for j in range(len(f[digits[i]])):
                tmp.append(f[digits[i]][j])
                generate(digits, i+1)
                tmp.pop()

        generate(digits, 0)
        return res