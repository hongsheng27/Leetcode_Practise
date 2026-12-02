class TimeMap:
    def __init__(self):
        self.storage = {} # {"foo": (1, "bar")}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.storage:
            self.storage[key] = []
        self.storage[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.storage: return ""
        machine = self.storage[key]
        l = 0
        r = len(machine) - 1
        while l <= r:
            m = (l + r + 1) // 2
            if int(machine[m][0]) <= timestamp:
                l = m + 1
            else:
                r = m - 1
        return machine[r][1] if r >= 0 else ""


        


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)