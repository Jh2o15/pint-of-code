"""LC 242 · Valid Anagram — Dec 10, 2026 (Week 2, day 1)

Version 1 (sort): O(n log n) time (Timsort) · O(n) memory.
Equivalent shortcut: return sorted(s) == sorted(t)

Error log:
- np.toarray doesn't exist; numpy isn't needed on LeetCode.
- array == array in numpy is element-wise -> "truth value is ambiguous" inside an if.
- range(len(s)-1) skips the last letter ("ab" vs "ac" returned True).
- Missing return when lengths differ -> returned None.

Version 2 (counting dict): O(n) time · O(1) memory (at most 26 keys).
Fast C-backed alternatives: Counter(s) == Counter(t); all(s.count(c) == t.count(c) for c in set(s)).
Notes: `in dict` checks keys · .get(k, 0) only reads (doesn't write) · .values() for the counts.
"""


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sorted_s = sorted(s)
        sorted_t = sorted(t)
        if len(t) == len(s):
            for i in range(len(s)):
                if sorted_s[i] != sorted_t[i]:
                    return False
            return True
        return False


class SolutionDict:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        count = {}
        for i in range(len(s)):
            count[s[i]] = count.get(s[i], 0) + 1
            count[t[i]] = count.get(t[i], 0) - 1
        for c in count.values():
            if c != 0:
                return False
        return True
