class Solution:
    def canFinish(self, numCourses: int, prereqs: List[List[int]]) -> bool:
        adjList = {i:[] for i in range(numCourses)}
        for course, prereq in prereqs:
            adjList[course].append(prereq)
        
        visiting = set()

        def dfs(crs):
            if crs in visiting:
                return False

            if adjList[crs] == []:
                return True

            visiting.add(crs)

            for req in adjList[crs]:
                if not dfs(req): return False
            
            visiting.remove(crs)
            adjList[crs] = []
            return True
        
        for crs in range(numCourses):
            if not dfs(crs): return False
        
        return True
            

        