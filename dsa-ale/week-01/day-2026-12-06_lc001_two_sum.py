"""LC 1 · Two Sum — Dec 6, 2026 (Week 1 review)

Idea: nums[i] = target - nums[j]. At each position the number I need is fixed;
check whether I've already seen it, using a dict number -> index.
Time O(n) · Memory O(n). (Two-loop version: O(n^2).)

Error log:
- Sorting with np.sort changes the original indices.
- Don't hard-code the target (== 9).
- In the dict, the KEY is what I search for (the number) and the VALUE is what I return (the index).
- `x in dict` checks keys in O(1).
"""


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}  # number -> index
        for idx, value in enumerate(nums):
            need = target - value
            if need in seen:
                return [seen[need], idx]
            seen[value] = idx
