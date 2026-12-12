"""LC 167 · Two Sum II (Input Array Is Sorted) — Dec 12, 2026 (Week 2)

Idea: sorted array -> i at the start, j at the end, look at the SUM.
- sum > target -> j -= 1 (smaller number, the sum goes down)
- sum < target -> i += 1 (bigger number, the sum goes up)
- sum == target -> return 1-based indices
Time O(n) · Memory O(1).

Error log:
- Return indices, not values; and 1-based: [i+1, j+1].
- numbers[j] > target fails with negatives (e.g. [-3, 5], target 2): compare the sum, not one element.
- If no branch moves a pointer -> infinite loop.
- An if after covering >, < and == is dead code.
"""


class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        i, j = 0, len(numbers) - 1
        while i < j:
            current_value = numbers[i] + numbers[j]
            if current_value > target:
                j -= 1
            elif current_value < target:
                i += 1
            else:
                return [i + 1, j + 1]
        return []
