class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left = 0
        right = len(matrix) * len(matrix[0]) - 1
    
    
        while left <= right:
            mid = left + (right - left) // 2
            row = mid // len(matrix[0])
            col = mid % len(matrix[0])
        
            if target < matrix[row][col]:
                right = mid-1
            elif target > matrix[row][col]:
                left = mid +1
            else:
                return  True
        return False

        # row = 0
        # col = 0
        # last_element = len(matrix[0])-1
    
        # while row <= len(matrix)-1:
        #     if matrix[row][col] <= target:
        #         if matrix[row][last_element] >= target:
        #             left = 0
        #             right = last_element
        #             mid = left + (right-left)//2
        #             while left <= right:
        #                 mid = left + (right-left)//2
        #                 if target < matrix[row][mid]:
        #                     right = mid - 1
                    
        #                 elif target >  matrix[row][mid]:
        #                     left = mid +1
                
        #                 else:
        #                     return True
        #             return False
                    
        #         else: 
        #             row +=1
        #             col = 0
        #     else:
        #         return False
        # return False
                
                

