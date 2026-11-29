
class Solution:
    def friendRequests(self, n, restrictions, requests):

        parent = list(range(n))
        size = [1] * n

        # Find function
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        # Union function
        def union(x, y):
            rootX = find(x)
            rootY = find(y)

            if rootX == rootY:
                return

            if size[rootX] < size[rootY]:
                rootX, rootY = rootY, rootX

            parent[rootY] = rootX
            size[rootX] += size[rootY]

        ans = []

        for u, v in requests:

            rootU = find(u)
            rootV = find(v)

            # Already friends
            if rootU == rootV:
                ans.append(True)
                continue

            valid = True

            # Check all restrictions
            for x, y in restrictions:

                rootX = find(x)
                rootY = find(y)

                if (rootU == rootX and rootV == rootY) or \
                   (rootU == rootY and rootV == rootX):

                    valid = False
                    break

            if valid:
                union(u, v)
                ans.append(True)
            else:
                ans.append(False)

        return ans
