class Solution:
    def validPalindrome(self, s: str) -> bool:
        count = 1
        return self.check1(s, 0, len(s) - 1, 1) or self.check2(s, 0, len(s) - 1, 1)

    def check1(self, s:str, l:int, h:int, count:int):
        if l >= h:
            return True
        if s[l] != s[h]:
            if count > 0:
                return self.check1(s, l, h-1, count - 1)
            else:
                return False

        return self.check1(s, l+1, h-1, count)

    def check2(self, s:str, l:int, h:int, count:int):
        if l >= h:
            return True
        if s[l] != s[h]:
            if count > 0:
                return self.check2(s, l+1, h, count - 1)
            else:
                return False

        return self.check2(s, l+1, h-1, count)
