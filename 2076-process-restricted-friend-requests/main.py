class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        fgroups = []
        for i in range(n):
            fgroups.append(i)
        res = []
        # [0, 1, 2, 3, 4]
        for i in range(len(requests)):
            # first is to get their fg 
            u = requests[i][0]
            v = requests[i][1]

            # check if they r alr in the same group
            if fgroups[u] == fgroups[v]:
                res.append(True)
                continue
            # check all restrictions
            collision = False
            for j in range(len(restrictions)):
                x = restrictions[j][0]
                y = restrictions[j][1]
                if (fgroups[u] == fgroups[x] and fgroups[v] == fgroups[y]) or (fgroups[u] == fgroups[y] and fgroups[v] == fgroups[x]):
                    res.append(False)
                    collision = True
                    break
            # if collision is detected, continue to next request
            if (collision):
                continue
            # if none, commit the new fgroups and proceed
            replace = fgroups[v]
            for j in range(len(fgroups)):
                if fgroups[j] == replace:
                    fgroups[j] = fgroups[u]
            res.append(True)
        return res
