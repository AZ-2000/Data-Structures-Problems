class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:

        new_num = []
        carry = 0
        for i in range(len(digits)-1, -1, -1):
            if i == len(digits)-1:
                digits[i] += 1
            digits[i] += carry
            number = digits[i] % 10
            carry = digits[i] // 10
            new_num.append(number)
            if i == 0 and carry:
                new_num.append(carry)

        return new_num[::-1]