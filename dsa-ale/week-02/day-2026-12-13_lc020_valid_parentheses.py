"""LC 20 · Valid Parentheses — Dec 13, 2026 (Week 2)

Idea: stack (LIFO). Push every opening bracket; on a closing bracket, pop the
last opener and check it is its pair. Valid only if the stack ends empty.
Time O(n) · Memory O(n).

Error log:
- Palindrome / mirror idea fails: "()[]{}" is valid but not a mirror.
- Comparing only adjacent positions fails: "([])".
- Recursion works in theory (call stack = stack) but an explicit stack is simpler
  and avoids RecursionError on long inputs.
- Stack created inside the loop -> reset on every character.
- Comparing the opener with the closer directly ('(' != ')') -> use dic[opener].
- s.pop(): strings have no pop; the stack is tmp. Lists use append/pop.
- Closing bracket with an empty stack -> IndexError; check len(tmp) == 0 first.
- Python booleans are True/False (capital letter).
- End: return len(tmp) == 0, not True ("((" is invalid); an `if` without else returns None.
"""


class Solution:
    def isValid(self, s: str) -> bool:
        dic = {'(': ')', '[': ']', '{': '}'}
        tmp = []
        for c in s:
            if c in dic:
                tmp.append(c)
            else:
                if len(tmp) == 0:
                    return False
                abierto = tmp.pop()
                if dic[abierto] != c:
                    return False
        return len(tmp) == 0
