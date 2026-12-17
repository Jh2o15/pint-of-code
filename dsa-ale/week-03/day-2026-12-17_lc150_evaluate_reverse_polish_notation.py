"""LC 150 · Evaluate Reverse Polish Notation — Dec 17, 2026 (Week 3)

Idea: stack. Numbers are pushed; an operator pops the right operand (b) first,
then the left one (a), and pushes a (op) b back, so the result becomes a number
for the next operator. At the end the stack holds only the answer.
Time O(n) · Memory O(n).
Alternative: recursion from the end (last token = root of the expression tree),
right operand first; same idea via the call stack, but deep inputs risk RecursionError.

Error log:
- Looking at tokens[i-1], tokens[i-2] instead of the stack breaks on nested
  expressions: ["4","13","5","/","+"] -> at "+" the previous token is "/".
- Pop from the stack (carrier), not from tokens (never modify a list while looping over it).
- Tokens are strings: push int(t).
- "-11".isdigit() is False -> test "is it an operator?" and treat everything else as a number.
- if/if/if/else: the else only belongs to the last if -> use elif.
- Order matters for - and /: the first pop is the RIGHT operand. -b + a == a - b.
- Division truncates toward zero: int(a / b), not // (different for negatives).
- range(0, len(tokens) - 1) skips the last token.
"""


class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        carrier = []
        for t in tokens:
            if t not in ['*', '+', '-', '/']:
                carrier.append(int(t))
            elif t == '*':
                value = carrier.pop() * carrier.pop()
                carrier.append(value)
            elif t == '+':
                value = carrier.pop() + carrier.pop()
                carrier.append(value)
            elif t == '-':
                value = -carrier.pop() + carrier.pop()
                carrier.append(value)
            elif t == '/':
                b = carrier.pop()
                a = carrier.pop()
                value = int(a / b)
                carrier.append(value)
        return carrier[0]
