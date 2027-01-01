def strip_number(n):
    digits = []
    while n > 0:
        d = n%10
        digits.append(d)
        n //= 10
    return digits

class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        res = 0
        while res != 1:
            digits = strip_number(n)
            for d in digits:
                res += d*d
            if res in seen:
                return False
            if res == 1:
                return True
            else:
                seen.add(res)
                n = res
                res = 0

        


