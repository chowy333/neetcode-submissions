class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        prereq = {i: [] for i in range(numCourses)}

        for n, p in prerequisites:
            prereq[n].append(p)

        output = []

        visited, cycle = set(), set()

        def dfs(i):
            if i in visited:
                return True
            if i in cycle:
                return False
            
            cycle.add(i)
            for p in prereq[i]:
                if not dfs(p):
                    return False
            cycle.remove(i)      
            visited.add(i)
            output.append(i)
            return True
         
        for c in range(numCourses):
            if not dfs(c):
                return []
        return output
