
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        if n > m:
            return False

        # Find earliest positions matching s's prefix in t
        left = [-1] * (n + 1)
        left[0] = 0

        j = 0
        for i in range(m):
            if j < n and s[j] == t[i]:
                j += 1
                left[j] = i + 1

        if j == n:
            return True

        # Find latest positions matching s's suffix in t
        right = [-1] * (n + 1)
        right[n] = m

        j = n - 1
        for i in range(m - 1, -1, -1):
            if j >= 0 and s[j] == t[i]:
                right[j] = i
                j -= 1

        # Check whether one character can be replaced
        for k in range(n):
            if left[k] != -1 and right[k + 1] != -1:
                if left[k] < right[k + 1]:
                    return True

        return False
