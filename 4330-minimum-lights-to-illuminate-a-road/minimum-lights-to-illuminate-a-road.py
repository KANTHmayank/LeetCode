class Solution:
    def minLights(self, lights: list[int]) -> int:

        n = len(lights)
        
        # data = [[0]*3 for i in range(n)]

        diff = [0]* (n+1)

        for i in range(n):
            # data[i][0] = max(0, i- lights[i])
            # data[i][1] = min(n-1, i + lights[i])

            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n-1, i + lights[i])
                diff[left] += 1
                diff[right + 1] -= 1

        # illuminated = [0,0]
        lit = [0]*n

        curr = 0
        for i in range(n):
            curr += diff[i]
            lit[i] = curr
       

        count = 0
        
        i =0
        while i < n:
            if lit[i] == 0:
                count += 1
                i += 3
            else:
                i += 1

        return count
