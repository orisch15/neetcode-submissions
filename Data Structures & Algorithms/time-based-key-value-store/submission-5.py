class TimeMap:

    def __init__(self):
        self.dicMap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        # since the timestamps are strictly increasing the array will be sorted by timestamp
        if key not in self.dicMap:
            self.dicMap[key] = []            

        self.dicMap[key].append((timestamp, value))
        
        
    def get(self, key: str, timestamp: int) -> str:
        if key not in self.dicMap:
            return ""
        arr = self.dicMap[key]
        if timestamp < arr[0][0]:
            return ""

        return self.binarySearch(arr, timestamp)

    def binarySearch(self, arr, timestamp):
        l, r = 0, len(arr) - 1
        while l <= r:
            mid = (l + r) // 2
            if arr[mid][0] == timestamp:
                return arr[mid][1]
            elif arr[mid][0] > timestamp:
                r = mid - 1
            else:
                l = mid + 1

        return arr[r][1]










        
