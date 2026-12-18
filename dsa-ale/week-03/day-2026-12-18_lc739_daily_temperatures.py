"""LC 739 · Daily Temperatures — Dec 18, 2026 (Week 3)

Idea: monotonic stack of INDICES of days still waiting for a warmer day
(temperatures in the stack go from high to low). When a warmer day arrives,
it pops every colder pending day and writes answer[j] = i - j: a chain reaction
that stops at the first day that is greater or equal. Days left at the end keep 0.
Time O(n) amortized: each index is pushed once and popped at most once (<= 2n ops).
Memory O(n).

Error log / insights:
- Store indices, not temperatures: the wait is i - j, and temps[j] is still available.
- pop() returns the element, so nothing is lost: answer[j] records the result.
- while, not if: one warm day can resolve several pending days.
- Strictly greater (>): equal temperatures don't resolve each other.
- A while inside a for is not automatically O(n^2): count total pushes/pops.
"""


class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        answer = [0] * len(temperatures)
        stack = []
        for idx, value in enumerate(temperatures):
            while len(stack) != 0 and value > temperatures[stack[-1]]:
                j = stack.pop()
                answer[j] = idx - j
            stack.append(idx)
        return answer
