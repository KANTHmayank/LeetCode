class Solution:
    def isPalindrome(self, s: str, l = 0, h = None) -> bool:
        
        s1 = ''.join(char for char in s if char.isalnum()).lower()
        return self.check(s1, 0, len(s1) - 1)

    def check(self, s1, l = 0, h = None):
        if h is None:
            h = len(s1) - 1
        if l >= h:
            return True

        if s1[l] != s1[h]:
            return False
        return self.check(s1, l + 1, h - 1)
