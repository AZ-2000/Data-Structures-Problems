def pow(x, n):
    if n < 0:
        x = 1/x
        n = -n
    if x == 0:
        return 0
    if n == 0:
        return 1
    res = pow(x, n//2)
    res = res * res
    return x * res if n%2 else res


class Solution:
    def myPow(self, x: float, n: int) -> float:
        power = pow(x, n)
        return power


        