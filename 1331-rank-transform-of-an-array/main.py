class Solution:
    def arrayRankTransform(self, arr: list[int]) -> list[int]:
        copy = sorted(arr)
        copy_hash = {}
        i = 1
        for j in copy:
            if j not in copy_hash:
                copy_hash[j] = i
                i += 1
        ans = []
        for j in arr:
            ans.append(copy_hash[j])
        return ans 
        
