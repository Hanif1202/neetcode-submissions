class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0]* len(temperatures)
        curr_max = deque()

        for i in range(len(temperatures)):
            while curr_max:
                if temperatures[i] > temperatures[curr_max[-1]]:
                    prev = curr_max.pop()
                    result[prev] = i-prev
                else:
                    curr_max.append(i)
                    break
            curr_max.append(i)

        return result