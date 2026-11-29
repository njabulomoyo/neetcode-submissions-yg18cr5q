class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        prereq = defaultdict(list)
        for crs, pre in prerequisites:
            prereq[crs].append(pre)

        preReqPath = set()

        def helper(crs):
            if crs in preReqPath:
                return False
            if not prereq[crs]:
                return True
            
            preReqPath.add(crs)

            for pre in prereq[crs]:
                if not helper(pre): return False

            preReqPath.remove(crs)
            prereq[crs]=[]
            
            return True

        for crs in range(numCourses):
            if not helper(crs): return False
            
        return True
