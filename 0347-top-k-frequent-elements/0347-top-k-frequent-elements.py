class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        minHeap = []
        for num, freq in Counter(nums).items():
            heapq.heappush(minHeap, (freq, num))
            if len(minHeap) > k:
                heapq.heappop(minHeap)
        return [num for _, num in minHeap]
