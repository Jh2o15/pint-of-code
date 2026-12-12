"""LC 125 · Valid Palindrome (two-pointer challenge) — Dec 12, 2026 (Week 2)

Idea: i at the start, j at the end. Each iteration does ONE thing:
skip i, skip j, or compare (and if they match, move both toward the center).
Time O(n) · Memory O(1) extra.

Error log:
- Swapping is for REVERSING; to check a palindrome you only compare and move.
- return True inside the while -> exits on the first iteration.
- If they match and i/j don't move -> infinite loop ("aa").
- Skipping and comparing in the same iteration compares garbage -> use continue / elif.
- s.lower()[i] copies the whole string every time (O(n) memory, O(n^2) time); use s[i].lower().
"""


class Solution:
    def isPalindrome(self, s: str) -> bool:
        i, j = 0, len(s) - 1
        while i < j:
            if not s[j].isalnum():
                j -= 1
                continue
            if not s[i].isalnum():
                i += 1
                continue
            if s[i].lower() != s[j].lower():
                return False
            i += 1
            j -= 1
        return True
