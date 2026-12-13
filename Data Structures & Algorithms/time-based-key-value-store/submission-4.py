class TimeMap:

    def __init__(self):
        self.hash_table = {}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        
        if key in self.hash_table:
            self.hash_table[key].append((timestamp, value))
        else:
            self.hash_table[key] = [(timestamp, value)]
        
    def get(self, key: str, timestamp: int) -> str:
        if key not in self.hash_table:
            return ""
        l = 0
        values = self.hash_table[key]
        r = len(values)-1
        best = -1

        while l<=r:
            mid = l + (r-l)//2
            if values[mid][0] <= timestamp:
                best=mid
                l = mid+1
            elif values[mid][0] >timestamp:
                r = mid-1

        if best == -1:
            return ""
        return values[best][1]
        
        
