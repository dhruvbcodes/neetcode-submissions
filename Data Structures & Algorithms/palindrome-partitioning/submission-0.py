class Solution:
    def partition(self, s: str) -> List[List[str]]:

        res = []
        s = list(s)

        def explore(i, curr):

            if i >= len(s):
                res.append(curr.copy())
                return None
            
            for j in range(i, len(s)):
                if s[i:j+1] == s[i:j+1][::-1]:
                    curr.append("".join(s[i:j+1]))
                    explore(j+1, curr)
                    curr.pop()
        
        explore(0, [])
        return res
        