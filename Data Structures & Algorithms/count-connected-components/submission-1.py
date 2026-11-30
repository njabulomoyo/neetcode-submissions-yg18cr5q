class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = defaultdict(list)

        for i, j in edges:
            graph[i].append(j)
            graph[j].append(i)

        visited = set()
        connected = 0
        def helper(node, prev):
            if node in visited:
                return
            visited.add(node)
            for nei in graph[node]:
                if nei == prev:
                    continue
                helper(nei, node)

            
        for node in range(n):
            if node not in visited:
                helper(node, None)
                connected += 1

        return connected



