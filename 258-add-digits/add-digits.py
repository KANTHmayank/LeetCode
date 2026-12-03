class Solution:
    
    def addDigits(self, num: int, sumD:int = None) -> int:
        if sumD is None:
            sumD = 0
        if num == 0:
            if sumD//2 <= 4:
                return sumD
            else:
                num = sumD
                sumD = 0
                return self.addDigits(num, sumD)  

        sumD += num % 10
        return self.addDigits(num // 10, sumD)