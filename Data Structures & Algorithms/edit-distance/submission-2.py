class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m = len(word1)
        n = len(word2)
        
        cache = {}
        def dfs(i,j):
            if i==m:
                return n-j
            if j==n:
                return m-i
            if word1[i]==word2[j]:
                return dfs(i+1,j+1)
            key = (i,j)
            if key in cache:
                return cache[key]
            else:
                insert = dfs(i,j+1)
                delete = dfs(i+1,j)
                replace = dfs(i+1,j+1)
                ans = 1+min(insert, delete, replace)
            cache[key]=ans
            return ans
        
        return dfs(0,0)
            