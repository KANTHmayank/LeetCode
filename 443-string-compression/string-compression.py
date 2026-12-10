class Solution:
    def compress(self, chars: list[str]) -> int:
        i = 0
        j = 1
        count = 1
        while j < len(chars):
            if chars[j] == chars[i]:
                count += 1
                j += 1

            else:
                if count < 2:
                    i += 1
                    chars[i] = chars[j]
                    j += 1
                    
                elif count < 10:
                    chars[i + 1] = str(count)
                    chars[i + 2] = chars[j]
                    i += 2
                    count = 0
                else:
                    k= i + 1
                    while count > 0:
                        
                        chars[k] = str(count % 10)
                        count = count // 10
                        k += 1
                    chars[i + 1:k] = chars[i + 1:k][::-1]
                    i = k
                    chars[k] = chars[j]

        if 1 < count < 10:

            chars[i + 1] = str(count)
            i += 1
            
        elif count >= 10:
            k= i + 1
            while count > 0:

                chars[k] = str(count % 10) 
                count = count // 10
                k += 1
            chars[i + 1:k] = chars[i + 1:k][::-1]
            i = k - 1
            

        return i + 1
      
                    