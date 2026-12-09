def dfs(matrix, i, j):
    rows = len(matrix)
    cols = len(matrix[0])
    if i < 0 or j < 0 or i >= rows or j >= cols:
        return False
    if matrix[i][j] == 0:
        return False
    if i == rows - 1 and j == cols - 1:
        return True
    matrix[i][j] = 0
    return (
        dfs(matrix, i, j + 1) or  
        dfs(matrix, i + 1, j) or  
        dfs(matrix, i, j - 1) or  
        dfs(matrix, i - 1, j)     
    )