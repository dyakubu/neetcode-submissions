class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:

        numRows = len(matrix)
        numCols = len(matrix[0])
        spiral = []

        def _spiral_helper(start_row, end_row, start_col, end_col):

            if start_row > end_row or start_col > end_col:
                return

            if start_row >= numRows or start_col >= numCols:
                return

            if start_row == end_row:
                for col in range(start_col, end_col+1):
                    spiral.append(matrix[start_row][col])
                return

            if start_col == end_col:
                for row in range(start_row, end_row+1):
                    spiral.append(matrix[row][start_col])
                return

            if start_row > end_row or start_col > end_col:
                return

            if start_row >= numRows or start_col >= numCols:
                return
            
            if start_row < 0 or start_col < 0:
                return

            # Top Row
            for col in range(start_col, end_col):
                spiral.append(matrix[start_row][col])
        
            
            # Right Column
            for row in range(start_row, end_row):
                spiral.append(matrix[row][end_col])
                
            
            # Bottom Row
            for col in range(end_col, start_col, -1):
                spiral.append(matrix[end_row][col])
                
            
            # Left Column
            for row in range(end_row, start_row, -1):
                spiral.append(matrix[row][start_col])
            
            _spiral_helper(start_row+1, end_row-1, start_col+1, end_col-1)


        _spiral_helper(0, len(matrix)-1, 0, len(matrix[0])-1)

        return spiral

        