class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        res = []

        def exp(op, cl, curr):

            if cl > op:
                return None

            if cl > n or op > n:
                return None

            if len(curr) == n*2:
                res.append(''.join(curr))
                return None
            
            if op < n:
                curr.append("(")
                exp(op+1, cl, curr)
                curr.pop()
            
            if cl < op:
                curr.append(")")
                exp(op, cl+1, curr)
                curr.pop()

        exp(0, 0, [])
        return res


        