class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # max_list=[]
        # left = 0
        # right = 0
        # counter = 0
        # k_window = []

        # while right < len(nums):
        #     if counter <k:
        #         k_window.append(nums[right])
        #         counter +=1
        #         right+=1
        #         if counter == k:
        #             max_list.append(max(k_window))
        #     else:
        #         left +=1
        #         right = left
        #         counter = 0
        #         k_window = []

        # return max_list

        output = []
        q = collections.deque()
        l = r = 0
        
        while r < len(nums):
            while q and nums[q[-1]]< nums[r]:
                q.pop()
            q.append(r)
            
            if l>q[0]:
                q.popleft()
            
            if (r+1) >=k:
                output.append(nums[q[0]])
                l +=1
            r +=1

        return output


        