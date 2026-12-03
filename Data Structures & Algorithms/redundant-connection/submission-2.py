class Solution:
    """
    -undirected graph, n edges
    -


    """
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        graph = defaultdict(list)

        for a,b in edges:
            graph[a].append(b)
            graph[b].append(a)

        cycle = set()
        cycleNodes = set()
        cycleStart = None
        cycleOn = True
        def dfs(node, prev):
            nonlocal cycleStart, cycleOn
            if node in cycle:
                cycleStart = node
                return True

            cycle.add(node)
            for nei in graph[node]:
                if prev == nei:
                    continue
                if dfs(nei, node):
                    if cycleOn != False:
                        cycleNodes.add(node)
                    if node == cycleStart:
                        cycleOn = False
                    return True

            return False

        dfs(1,None)
                     
        for u, v in reversed(edges):
            if u in cycleNodes and v in cycleNodes:
                return [u,v]

        return []

            

            

