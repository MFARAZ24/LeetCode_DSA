from collections import deque
from typing import List
class Solution:
    def specialNodes(self, n: int, edges: List[List[int]], x: int, y: int, z: int) -> int:

        #make graph for bfs

        graph = [[] for _ in range(n)]

        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)

        def bfs(start):
            dist = [-1]*n
            dist[start] = 0

            queue = deque([start])

            while queue:
                node = queue.popleft()

                for neighbor in graph[node]:
                    if dist[neighbor] ==-1:
                        dist[neighbor] = dist[node]+1
                        queue.append(neighbor)

            return dist

        dist_x = bfs(x)
        dist_y = bfs(y)
        dist_z = bfs(z)

        count = 0

        for i in range(n):
            a,b,c = sorted([dist_x[i],dist_y[i],dist_z[i]])


            if a*a+b*b == c*c:
                count = count+1
        return count

        




            # find the differences between the nodes wrt edges

            

            # do ascending order

            #calculate pythogorean triplet



        