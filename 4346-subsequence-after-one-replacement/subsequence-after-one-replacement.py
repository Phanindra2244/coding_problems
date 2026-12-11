class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m = len(s)
        n = len(t)
        left = [-1] * m
        right = [n] * m
        j = 0
        for i in range(m):
            while j < n and s[i] != t[j]:
                j += 1
            if j == n:
                break
            left[i] = j
            j += 1
        j = n - 1
        for i in range(m - 1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1
            if j < 0:
                break
            right[i] = j
            j -= 1
        if left[m - 1] != -1:
            return True        
        for i in range(m):
            l = -1 if i == 0 else left[i - 1]
            r = n if i == m - 1 else right[i + 1]
            if (i == 0 or l != -1) and \
               (i == m - 1 or r != n):
                if l + 1 < r:
                    return True
        return False