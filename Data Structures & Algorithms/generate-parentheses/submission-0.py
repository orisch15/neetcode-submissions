class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        def bckpp(op, cl, cur):
            if op == cl and op + cl == 2*n:
                res.append("".join(cur))
                return
            elif op + cl > 2*n:
                return
            cur.append("(")
            bckpp(op + 1, cl, cur)
            cur.pop()

            if cl < op:
                cur.append(")")
                bckpp(op, cl + 1, cur)
                cur.pop()           

        bckpp(0,0,[])

        return res