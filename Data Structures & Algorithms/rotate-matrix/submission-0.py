class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:

        for row in range(len(matrix)):
            for col in range(len(matrix[0])):
                if row < col:
                    matrix[row][col], matrix[col][row] = matrix[col][row], matrix[row][col]

        left, right = 0, 0

        n = len(matrix) 
        if n % 2 == 0:
            left, right = (n//2)-1, (n//2)
        else:
            left = right = n//2

        print(matrix)
        while left >= 0 and right < len(matrix[0]):
            for row in range(len(matrix)):
                print(left, right, row)
                print(f"swapping {matrix[row][left]} with {matrix[row][right]}")
                matrix[row][left], matrix[row][right] = matrix[row][right], matrix[row][left]
            left -= 1
            right += 1
        
 



        