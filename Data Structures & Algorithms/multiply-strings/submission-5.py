class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        hashmap = {"0":0,
            "1":1,
        "2":2,
        "3":3,
        "4":4,
        "5":5,
        "6":6,
        "7":7,
        "8":8,
        "9":9}
        if num1 == "0" or num2 == "0":
            return "0"
        num_1 = []
        num_2 = []
        for i in range(len(num1)):
            if len(num1) - 1 - i >= 0:
                num_1.append(hashmap[num1[i]] * 10**(len(num1)-1-i))
        for j in range(len(num2)):
            if len(num2) - 1 - j >= 0:
                num_2.append(hashmap[num2[j]] * 10**(len(num2)-1-j))
        if len(num_1) < len(num_2):
            tmp = num_2
            num_2 = num_1
            num_1 = tmp
        j = 0
        print(num_1, num_2)
        res = 0
        for i in range(len(num_1)):
            for j in range(len(num_2)):
                res += num_1[i] * num_2[j]
        return str(res)
            

