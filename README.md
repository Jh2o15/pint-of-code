# 🍺 pint-of-code

My daily practice log on the road to ML research engineering: algorithms (LeetCode problems, following the NeetCode 150 list) and ML built from scratch.
Two tracks: **`dsa-ale/`** for algorithms and **`porter-ml/`** for ML from scratch, each with one folder per week and one file per problem. Each file starts with the idea, its time and memory complexity, and an **error log**: the mistakes I made on the way, so I don't make them twice.

*Notes and docstrings are in English. Code is in Python.*

## Progress
| Track | Done |
| --- | --- |
| Algorithms (LeetCode · NeetCode 150 list) | 10 |
| ML from scratch | 2 |

## Index by topic
### Arrays & hashing
| # | Problem | Idea | Time · Memory | File |
| --- | --- | --- | --- | --- |
| 1 | Two Sum | dict number → index | O(n) · O(n) | [week 1](dsa-ale/week-01/day-2026-12-06_lc001_two_sum.py) |
| 217 | Contains Duplicate | set of seen values | O(n) · O(n) | [week 1](dsa-ale/week-01/day-2026-12-06_lc217_contains_duplicate.py) |
| 242 | Valid Anagram | sort, or count letters | O(n) · O(1) | [week 2](dsa-ale/week-02/day-2026-12-10_lc242_valid_anagram.py) |
| 49 | Group Anagrams | signature as dict key | O(n·k log k) · O(n·k) | [week 2](dsa-ale/week-02/day-2026-12-10_lc049_group_anagrams.py) |

### Two pointers
| # | Problem | Idea | Time · Memory | File |
| --- | --- | --- | --- | --- |
| 125 | Valid Palindrome | filter + mirror; then two pointers | O(n) · O(1) | [v1](dsa-ale/week-02/day-2026-12-11_lc125_valid_palindrome.py) · [two pointers](dsa-ale/week-02/day-2026-12-12_lc125_valid_palindrome_two_pointers.py) |
| 167 | Two Sum II | move by comparing the sum | O(n) · O(1) | [week 2](dsa-ale/week-02/day-2026-12-12_lc167_two_sum_ii.py) |

### Stack
| # | Problem | Idea | Time · Memory | File |
| --- | --- | --- | --- | --- |
| 20 | Valid Parentheses | push openers, pop and match on closers | O(n) · O(n) | [week 2](dsa-ale/week-02/day-2026-12-13_lc020_valid_parentheses.py) |
| 155 | Min Stack | second stack with the minimum at each level | O(1) per op · O(n) | [week 3](dsa-ale/week-03/day-2026-12-16_lc155_min_stack.py) |
| 150 | Evaluate Reverse Polish Notation | push numbers; operator pops b, a and pushes a op b | O(n) · O(n) | [week 3](dsa-ale/week-03/day-2026-12-17_lc150_evaluate_reverse_polish_notation.py) |
| 739 | Daily Temperatures | monotonic stack of waiting indices; a warmer day pops them | O(n) · O(n) | [week 3](dsa-ale/week-03/day-2026-12-18_lc739_daily_temperatures.py) |

### ML from scratch
| Topic | What I checked | File |
| --- | --- | --- |
| Autograd | dy/dw of a tanh neuron: PyTorch vs. by hand | [week 2](porter-ml/week-02/day-2026-12-12_autograd_tanh_check.py) |
| MLP | 2→4→1 nn.Module trained with SGD (loss 1.37 → 0.01 in 500 steps) | [week 2](porter-ml/week-02/day-2026-12-12_mlp_nn_module.py) |

## Review cards
- [Week 2](cards/cards-week-02.md)

## File naming
`dsa-ale/week-NN/day-YYYY-MM-DD_lcNNN_name.py` for algorithms · `porter-ml/week-NN/day-YYYY-MM-DD_topic.py` for ML · `cards/cards-week-NN.md` for review cards.
New files are added to the index above the same day.

<!-- Workflow: paste the solution in chat; it is saved here with complexity notes and an error log at the top (in English), and this index is updated. -->
