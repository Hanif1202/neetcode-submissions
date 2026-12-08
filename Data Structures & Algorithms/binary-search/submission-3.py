class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums)-1
        mid = left + (right-left)//2

        while left<len(nums) and right>=0:
            mid = left + (right-left)//2
            if target < nums[mid]:
                right-=1
            elif target > nums[mid]:
                left+=1
            else:
                return mid
        return -1


