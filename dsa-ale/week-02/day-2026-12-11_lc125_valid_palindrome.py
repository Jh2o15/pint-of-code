"""LC 125 · Valid Palindrome — Dec 11, 2026 (Week 2, day 2)

Idea: keep only lowercase letters/digits and compare i with its mirror n-1-i.
Time O(n) · Memory O(n) (the `phrase` list).
Follow-up (challenge): two pointers directly on s -> O(1) extra memory.

Error log:
- split(s, [...]) doesn't exist; better to keep only what DOES count with c.isalnum().
- Convert to lowercase (c.lower()).
- The mirror of idx is n-1-idx, not n-idx (out of range).
- & is bitwise AND; conditions use `and`.
- s.isalnum() checks the whole string; c.isalnum() checks one character.
- x[::-1] creates a reversed copy (O(n) memory).
"""


class Solution:
    def isPalindrome(self, s: str) -> bool:
        phrase = [c.lower() for c in s if c.isalnum()]
        r_len = len(phrase) - 1
        for idx, value in enumerate(phrase):
            if phrase[idx] != phrase[r_len - idx] and idx < r_len - idx:
                return False
        return True


class SolutionShort:
    def isPalindrome(self, s: str) -> bool:
        chars = [c.lower() for c in s if c.isalnum()]
        return chars == chars[::-1]
