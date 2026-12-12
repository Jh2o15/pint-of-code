"""LC 217 · Contains Duplicate — Dec 6, 2026 (Week 1 review)

Idea: one pass, storing what I've seen in a set; if a value shows up again, return True.
Time O(n) (set lookups are O(1) on average) · Memory O(n).
Note: len(set(nums)) != len(nums) has the same complexity but loses the early exit.
Style: use local variables, not self.
"""


class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = set()
        for x in nums:
            if x in seen:
                return True
            seen.add(x)
        return False
