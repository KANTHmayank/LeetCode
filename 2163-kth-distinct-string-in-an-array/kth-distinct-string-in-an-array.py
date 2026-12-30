class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        f = {}

        for i in range(len(arr)):
            f[arr[i]] = f.get(arr[i],0) + 1

        count = 0
        for i in range(len(arr)):
            if f[arr[i]] == 1:
                count += 1
                if count == k:
                    return arr[i]
        return ""