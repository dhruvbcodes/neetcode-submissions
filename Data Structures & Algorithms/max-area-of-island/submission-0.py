class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        r = len(grid)
        c = len(grid[0])
        visited = set()
        ans = 0

        def explore(r, c, visited):

            nonlocal siz

            if r < 0 or r >= len(grid) or c < 0 or c >= len(grid[0]) or (r,c) in visited:
                return 
            
            if (r,c) not in visited and grid[r][c] == 1:
                visited.add((r,c))
                siz += 1
            else:
                return 
            
            dirs = [(0,1),(1,0),(-1,0),(0,-1)]

            for rw,cl in dirs:
                count = explore(r + rw, c + cl, visited)
            

            return siz
                
        for row in range(r):
            for col in range(c):

                if grid[row][col] == 1:
                    siz = 0
                    explore(row,col,visited)
                    ans = max(ans,siz)
                
        
        return ans
        