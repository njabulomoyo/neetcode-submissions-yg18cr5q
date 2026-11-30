class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n-1:
            return False

        graph = defaultdict(list)

        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)

        #{}
        visited = set()
        def helper(crs, prev):
            if crs in visited:
                return False

            visited.add(crs)
            for neighbor in graph[crs]:
                if neighbor == prev:
                    continue
                if not helper(neighbor, crs): return False

            return True
            

        if not helper(0, None):
            return False

        return len(visited) == n





