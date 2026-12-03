class Solution:
    def furthestBuilding(self, heights: list[int], bricks: int, ladders: int) -> int:
        if len(heights) == 1:
            return 0

        req = [0]
        for i in range(1, len(heights)):
            brick = heights[i] - heights[i - 1] if heights[i] > heights[i - 1] else 0
            req.append(brick)
        heap = []
        curr_bricks = 0
        for i in range(len(heights)):
            if req[i] == 0:
                continue
            else:
                heapq.heappush(heap, -req[i])
                curr_bricks += req[i]
            if curr_bricks > bricks:
                if ladders > 0:
                    curr_bricks -= -heapq.heappop(heap)
                    ladders -= 1
                else:
                    return i - 1
        return len(heights) - 1
        