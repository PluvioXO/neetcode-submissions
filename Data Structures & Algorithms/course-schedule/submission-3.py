class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # we should track the courses we have seen and then if the number matches numCourses then we can assume that we have seen all of the courses. 

        cache = {} 
        graph = {} 
        if len(prerequisites) == 0: 
            return True; 
        for course, preq in prerequisites:
            if preq not in graph:
                graph[preq] = []
            graph[preq].append(course)
        # graph(course) -> children_courses. 
        
        def search(course, seen):
            nonlocal cache; 
            # seen is a set to avoid cycles. 
            if course in cache: 
                return cache[course]
            elif course in seen:
                cache[course] = False 
            elif course in graph and len(graph[course]) > 0: 
                seen.add(course)
                res = [] 
                for childCourse in graph[course]:
                    res.append(search(childCourse, seen))
                cache[course] = all(res)
            else:
                cache[course] = True
            return cache[course] 
        res = [] 
        for course in graph.keys():
            res.append(search(course, set()))
        return all(res)
        # we can iterate over the key items in graph and call to detect cycles then return the ALL operation over. 
            

