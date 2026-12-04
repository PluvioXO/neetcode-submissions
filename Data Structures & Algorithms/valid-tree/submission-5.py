class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        graph = {}
        # we define the graph as Node : [connections]
        if len(edges) < 1:
            return True
        last = None 
        for edge in edges: 
            n1,n2 = edge
            if n1 not in graph:
                graph[n1] = [] 
            if n2 not in graph:
                graph[n2] = [] 
            graph[n1].append(n2)
            graph[n2].append(n1)
            last = n1; 

        callStack = [(None, n1)]
        seen = set()
        while len(callStack) > 0:
            prev, current = callStack.pop()
            if current in seen:
                return False; 
            for nxt in graph[current]:
                if nxt != prev:
                    callStack.append((current, nxt))
            seen.add(current)
        return len(seen) == len(graph)
           
        