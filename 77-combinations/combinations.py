class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        ans = []
        def backtrack(i , sub=[]):
            if len(sub) == k:
                ans.append(sub.copy())
                return
            if i == n+1:
                return
            sub.append(i)
            backtrack(i+1)
            sub.pop()
            backtrack(i+1)
        backtrack(1)
        return ans



        