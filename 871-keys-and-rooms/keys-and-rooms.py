class Solution:
    def canVisitAllRooms(self, rooms: List[List[int]]) -> bool:

        n = len(rooms)
        queue = deque([0])
        visited = [0] * n
        visited[0] = 1
        while queue:
            r = queue.popleft()
            for ele in rooms[r]:
                if not visited[ele]:
                    visited[ele] = 1
                    queue.append(ele)
        return sum(visited) == n
        
            



            

        

                    