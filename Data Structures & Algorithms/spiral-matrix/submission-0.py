class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        answer = []
        rows = len(matrix) 
        cols = len(matrix[0])
        top = 0
        bottom = rows - 1
        left = 0
        right = cols - 1
        while top <= bottom and left <= right:
            # from left to right
            for col in range(left,right+1):
                answer.append(matrix[top][col])
            top += 1
            # from top to bottom
            for row in range(top,bottom+1):
                answer.append(matrix[row][right])
            right -= 1
            # from right to left
            if top <= bottom:
                for col in range(right,left-1,-1):
                    answer.append(matrix[bottom][col])
                bottom -= 1
            # from bottom to top
            if left <= right:
                for row in range(bottom,top-1,-1):
                    answer.append(matrix[row][left])
                left += 1
        return answer