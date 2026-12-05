class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:

        ans = [] 

        for row in range(len(matrix[0])):
            ans.append([0] * len(matrix))

        for row in range(len(ans)):
            for col in range(len(ans[0])):
                ans[row][col] = matrix[col][row]

        return ans

    
        