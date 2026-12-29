from functools import lru_cache

class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        @lru_cache(None)
        def dfs(i: int, j: int) -> bool:
            if i >= len(s) and j >= len(p):
                return True
            if j >= len(p):
                return False

            first_match = i < len(s) and (s[i] == p[j] or p[j] == '.')

            if j + 1 < len(p) and p[j + 1] == '*':
                # zero occurrences of p[j]
                return (dfs(i, j + 2) or
                        (first_match and dfs(i + 1, j)))

            # no '*'
            if first_match:
                return dfs(i + 1, j + 1)

            return False

        return dfs(0, 0)