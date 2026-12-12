"""LC 49 · Group Anagrams — Dec 10, 2026 (Week 2, day 1)

Idea: every word has a "signature" shared by all of its anagrams.
Key = signature, value = list of words with that signature.
n = number of words, k = maximum word length.

Version 1 (signature = sorted letters): O(n · k log k) time · O(n · k) memory.
Version 2 (signature = count of the 26 letters): O(n · k) time.

Error log:
- Comparing words pairwise with is_anagram -> O(n^2 · k). Better: one signature per word.
- Dict keys must be immutable: list -> tuple or str.
- Initial value for a new group: [] (empty list), not the word; otherwise it's added twice.
- Typo groups/group -> NameError. Python uses None, not Null.
- sorted(word) sorts ONE word: O(k log k), not O(n^2).
"""


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = {}
        for word in strs:
            key = "".join(sorted(word))
            if key not in groups:
                groups[key] = []
            groups[key].append(word)
        return list(groups.values())


class SolutionCount:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = {}
        for word in strs:
            count = [0] * 26
            for c in word:
                count[ord(c) - ord("a")] += 1
            key = tuple(count)
            if key not in groups:
                groups[key] = []
            groups[key].append(word)
        return list(groups.values())
