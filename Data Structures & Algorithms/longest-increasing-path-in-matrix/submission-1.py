class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        ROWS, COLS = len(matrix), len(matrix[0])
        dp = {} # (r, c) -> LIP

        def dfs(row, col, prevVal):
            if (row < 0 or row == ROWS or col < 0 or col == COLS or matrix[row][col] <= prevVal):
                return 0

            if (row, col) in dp:
                return dp[(row, col)]

            result = 1
            result = max(result, 1 + dfs(row + 1, col, matrix[row][col]))
            result = max(result, 1 + dfs(row - 1, col, matrix[row][col]))
            result = max(result, 1 + dfs(row, col + 1, matrix[row][col]))
            result = max(result, 1 + dfs(row, col - 1, matrix[row][col]))
            dp[(row, col)] = result
            return result

        for row in range(ROWS):
            for col in range(COLS):
                dfs(row, col, -1)

        return max(dp.values())