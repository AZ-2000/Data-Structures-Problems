def dfs_matrix(m, row , col, row_length, col_length, starting, res):
    if row < len(m) and col < len(m[0]):
        res.append(m[row][col])
    if len(res) == len(m) * len(m[0]):
        return
    elif row == starting and col < col_length-1:
        dfs_matrix(m, row, col +1, row_length,col_length, starting,res)
    elif row < row_length - 1 and col == col_length - 1:
        dfs_matrix(m, row + 1, col,row_length,col_length, starting , res)
    elif row == row_length-1 and col > starting:
        dfs_matrix(m, row, col-1, row_length, col_length, starting, res)
    elif col == starting and row > starting + 1:
        dfs_matrix(m, row - 1, col, row_length, col_length, starting, res)
    elif col == starting and row == starting+1:
        dfs_matrix(m, row, col + 1, row_length - 1, col_length-1, starting + 1, res )
class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        
        res = []
        dfs_matrix(matrix, 0, 0, len(matrix),len(matrix[0]),0, res)
        return res