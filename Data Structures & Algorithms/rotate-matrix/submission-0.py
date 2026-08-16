class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        # hint -> 旋轉90 degress-> 可以拆解成 reverse 水平的 row, 再 transpose matrix 
        n = len(matrix)
        for row in range(n//2):
            matrix[row], matrix[n-1-row] = matrix[n-1-row], matrix[row]
        for row in range(n):
            for col in range(row+1,n):
                matrix[row][col], matrix[col][row] = matrix[col][row],matrix[row][col]
        
        
    