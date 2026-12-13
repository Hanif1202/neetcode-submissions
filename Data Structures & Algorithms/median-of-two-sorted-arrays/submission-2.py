class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:

        temp = nums1 + nums2
        temp.sort()
        r = len(temp)-1
        l = 0
        mid = l+(r-l)//2
        
        if len(temp) % 2 ==0:
            return (temp[mid]+temp[mid+1])/2
        else:
            return float(temp[mid])