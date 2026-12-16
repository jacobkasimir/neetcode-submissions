class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        n = len(nums)
        def dfs(cur, used):
            if len(cur) == n:
                res.append(cur.copy())

            for i in nums:
                if i  in used:
                    continue
                cur.append(i)
                used.add(i)    
                dfs(cur, used)
                used.remove(cur.pop())

        dfs([], set())
        return res
            