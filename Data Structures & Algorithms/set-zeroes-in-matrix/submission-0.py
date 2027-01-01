def zero_setter(m, i, j):
    for r in range(len(m)):
        if m[r][j] != "X":
            m[r][j] = 0
    for c in range(len(m[0])):
        if m[i][c] != "X":
            m[i][c] = 0

class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        m = matrix
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if m[i][j] == 0:
                    m[i][j] = "X"
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if m[i][j] == "X":
                    zero_setter(m,i,j)
        
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if m[i][j] == "X":
                    m[i][j] = 0
        