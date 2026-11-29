class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        prereq = defaultdict(list)
        for crs, pre in prerequisites:
            prereq[crs].append(pre)

        path, cycle = set(), set()
        output = []
        def helper(crs):
            if crs in path:
                return False
            if crs in cycle:
                return True

            path.add(crs)
            cycle.add(crs)
            for pre in prereq[crs]:
                if not helper(pre): return False
            
            path.remove(crs)
            cycle.add(crs)
            output.append(crs)

            return True

        for crs in range(numCourses):
            if not helper(crs): return []

        return output



