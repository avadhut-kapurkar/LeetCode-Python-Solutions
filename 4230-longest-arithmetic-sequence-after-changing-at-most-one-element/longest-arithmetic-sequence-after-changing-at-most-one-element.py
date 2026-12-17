
from typing import List

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        if n <= 2:
            return n

        diff = [nums[i + 1] - nums[i] for i in range(n - 1)]

        left = [1] * (n - 1)
        right = [1] * (n - 1)

        for i in range(1, n - 1):
            if diff[i] == diff[i - 1]:
                left[i] = left[i - 1] + 1

        for i in range(n - 3, -1, -1):
            if diff[i] == diff[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(left) + 1

        for i in range(1, n - 1):
            ans = max(ans, left[i - 1] + 2)
            ans = max(ans, right[i] + 2)

            total = nums[i + 1] - nums[i - 1]

            if total % 2 == 0:
                d = total // 2
                length = 3

                if i >= 2 and diff[i - 2] == d:
                    length += left[i - 2]

                if i + 1 < n - 1 and diff[i + 1] == d:
                    length += right[i + 1]

                ans = max(ans, length)

        return min(ans, n)
