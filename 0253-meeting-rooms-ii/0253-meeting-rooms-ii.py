class Solution:
    def minMeetingRooms(self, intervals: list[list[int]]) -> int:
        # [4,9],[4,17],[9,10]
        intervals.sort()
        minHeap = []
        res = 0
        
        for start, end in intervals:
            if minHeap and minHeap[0] <= start:
                heapq.heappop(minHeap)
            heapq.heappush(minHeap, end)
            res = max(res, len(minHeap))
        return res