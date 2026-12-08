class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = collections.deque()
        area = 0

        for i, height in enumerate(heights):
            while stack and height <= heights[stack[-1]]:
                temp = stack.pop()

                width = i if not stack else i - stack[-1] - 1
                area = max(area, heights[temp] * width)

            stack.append(i)

        while stack:
            temp = stack.pop()

            width = len(heights) if not stack else len(heights) - stack[-1] - 1
            area = max(area, heights[temp] * width)

        return area