class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        word = list(word)

        def dfs(m, n, curr, i):

            if curr == word:
                return True 

            if m >= len(board) or n >= len(board[0]) or m < 0 or n < 0 or i >= len(word):
                return False
            
            if board[m][n] == word[i] and (m,n) not in visited:
                curr.append(board[m][n])
                visited.add((m,n))
            else:
                return False
                        
            for x,y in [(1,0),(0,1),(-1,0),(0,-1)]:
                res = dfs(m+x,n+y,curr,i+1)
                if res:
                    return True
            
            curr.pop()
            visited.remove((m,n))

            return False
        
        for i in range(len(board)):
            for j in range(len(board[0])):
                visited = set()
                res = dfs(i,j,[],0)
                if res:
                    return True 
        
        return False
        
            


            


        