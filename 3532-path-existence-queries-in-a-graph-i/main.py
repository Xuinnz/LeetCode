class Solution:
    def pathExistenceQueries(self, n: int, nums: List[int], maxDiff: int, queries: List[List[int]]) -> List[bool]:
        ans = []
        # so it's not a whole jump, but we can jump in between
        # another thing, it can be from lower to higher or higher to lower.
        # got TLE. switching solution
        group = [0]
        grpNo = 0
        for i in range(1, len(nums)):
            if maxDiff >= nums[i] - nums[i - 1]:
                group.append(grpNo)
            else:
                grpNo += 1
                group.append(grpNo)
        for query in queries:
            if group[query[0]] == group[query[1]]:
                ans.append(True)
                continue
            ans.append(False)
        return ans 
            
