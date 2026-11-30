class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        graph = defaultdict(list)

        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)

        #{}
        path = set()
        nodes = 0
        def helper(crs, prev):
            nonlocal nodes
            if crs in path:
                return False

            if not graph[crs]:
                nodes += 1
                return True

            path.add(crs)
            for neighbor in graph[crs]:
                if neighbor == prev:
                    continue
                if not helper(neighbor, crs): return False
            nodes += 1
            path.remove(crs)
            graph[crs] = []

            return True
            

        if not helper(0, None):
            return False

        return nodes == n





