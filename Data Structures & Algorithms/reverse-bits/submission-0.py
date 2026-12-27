class Solution:
    def reverseBits(self, n: int) -> int:
        bits = []
        for _ in range(32):
            bits.append(n%2)
            n = n//2
        res = 0
        for bit in bits:
            res = res * 2 + bit
        return res