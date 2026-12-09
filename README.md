# LeetCode Solutions

My LeetCode practice in **Python** (plus SQL). Solutions are written and tested in VS Code with the LeetCode extension.

## No AI in Problem Solving

Every solution in this repo is written by me, without AI assistance. AI autocomplete (Copilot and inline suggestions) is turned off in this workspace's `.vscode/settings.json`, and no AI tools are used to generate or debug solutions.

(AI Usage in Git Setup & README Updates)

## Progress

| # | Problem | Difficulty | Approach | Time | Space |
|---|---------|------------|----------|------|-------|
| 1768 | [Merge Strings Alternately](https://leetcode.com/problems/merge-strings-alternately/) | Easy | Two pointers | O(n + m) | O(n + m) |
| 1071 | [Greatest Common Divisor of Strings](https://leetcode.com/problems/greatest-common-divisor-of-strings/) | Easy | Math (GCD) | O(n + m) | O(n + m) |
| 1431 | [Kids With the Greatest Number of Candies](https://leetcode.com/problems/kids-with-the-greatest-number-of-candies/) | Easy | Array (max + one pass) | O(n) | O(n) |
| 605 | [Can Place Flowers](https://leetcode.com/problems/can-place-flowers/) | Easy | Greedy (single pass) | O(n) | O(1) |

## Layout

- `NNNN.problem-name.py` — one file per problem (LeetCode extension naming)
- `lc.py` — local helpers: `check()`, linked list and tree builders
- `docs/python-fundamentals.html` — Python reference sheet
- `.vscode/` — editor, formatter, and debugger config

## Local testing template

Everything below `# @lc code=end` stays local and is not submitted.

```python
# @lc code=end


if __name__ == "__main__":
    from lc import check

    s = Solution()
    check(s.mergeAlternately("abc", "pqr"), "apbqcr", "example 1")
    check(s.mergeAlternately("ab", "pqrs"), "apbqrs", "example 2")
    check(s.mergeAlternately("abcd", "pq"), "apbqcd", "example 3")
```

Press **F5** → *Debug current LeetCode file* to step through with breakpoints.
