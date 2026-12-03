class Solution:
    def furthestBuilding(self, heights: list[int], bricks: int, ladders: int) -> int:
        if len(heights) == 1:
            return 0

        heap = []
        curr_bricks = 0
        for i in range(1, len(heights)):
            brick = max(0, heights[i] - heights[i - 1])
            if brick == 0:
                continue
            else:
                heapq.heappush(heap, -brick)
                curr_bricks += brick
            if curr_bricks > bricks:
                if ladders > 0:
                    curr_bricks -= -heapq.heappop(heap)
                    ladders -= 1
                else:
                    return i - 1
        return len(heights) - 1
        