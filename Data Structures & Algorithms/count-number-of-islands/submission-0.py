class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        r = len(grid)
        c = len(grid[0])
        visited = set()
        res = 0

        def explore(r, c, visited):

            if r < 0 or r >= len(grid) or c >= len(grid[0]) or c < 0 or (r,c) in visited:
                return 

            if grid[r][c] == "1":
                visited.add((r,c))
            else:
                return 
            
            
            dirs = [(0,1),(1,0),(-1,0),(0,-1)]

            for rw, co in dirs:
                explore(r+rw, c+co, visited)

        for row in range(r):
            for col in range(c):
                if (row,col) not in visited and grid[row][col] == "1":
                    explore(row,col,visited)
                    res += 1
        
        return res
                
        