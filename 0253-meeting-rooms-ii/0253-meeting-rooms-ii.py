class Solution:
    def minMeetingRooms(self, intervals: list[list[int]]) -> int:
        schedules = []
        for start, end in intervals:
            schedules.append((start, 1))
            schedules.append((end, -1))
        schedules.sort()
        res = total = 0
        for time, amount in schedules:
            total += amount
            res = max(res, total)
        return res