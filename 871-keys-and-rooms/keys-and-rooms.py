class Solution:
    def canVisitAllRooms(self, rooms: List[List[int]]) -> bool:

        def dfs(room,rooms,visited):
            visited[room] = 1

            for ele in rooms[room]:
                if not visited[ele]:
                    dfs(ele,rooms,visited)


        visited = [0] * len(rooms)
        dfs(0,rooms,visited)   
        return len(visited) == sum(visited)


            

        

                    