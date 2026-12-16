"""LC 155 · Min Stack — Dec 16, 2026 (Week 3)

Idea: two stacks that grow and shrink together. `min` stores, at each level,
the minimum of the stack up to that level, so popping restores the old minimum.
All operations O(1) · Memory O(n).

Error log:
- One `self.min` variable is not enough: after popping the minimum you lose the previous one.
- `min` without `self.` is a local variable and disappears after the method.
- No need to re-implement pop: lists already have append / pop / [-1]. The challenge is only getMin in O(1).
- obj.pop() (my method) and self.stack.pop() (the list's) are different methods, not recursion.
- Compare the new value with the previous minimum (self.min[-1]), not with itself (self.stack[-1]).
- First push: check the length AFTER appending (or use `if not self.min`), else IndexError on self.min[-1].
- Lists have no .top() or .min; use [-1]. len(self.stack.append) asks the length of a method.
- A missing `return` makes the method return None.
- Python lists are dynamic arrays: append is amortized O(1), pop is O(1), and they shrink when half empty.
"""


class MinStack:
    def __init__(self):
        self.stack = []
        self.min = []

    def push(self, value: int) -> None:
        self.stack.append(value)
        if len(self.stack) == 1:
            self.min.append(value)
        elif value < self.min[-1]:
            self.min.append(value)
        else:
            self.min.append(self.min[-1])

    def pop(self) -> None:
        self.stack.pop()
        self.min.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min[-1]
