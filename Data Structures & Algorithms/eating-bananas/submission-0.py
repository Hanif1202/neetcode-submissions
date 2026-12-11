class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #upper bound should be max(piles)
        #1,2,3,4,5,6
        #1,2,3,4,5
        #1,2,3,4,5,6,7,8,9,10

        upper_bound = max(piles)
        lower_bound = 1
    
        while lower_bound < upper_bound:
            time_taken = 0
            k = lower_bound + (upper_bound-lower_bound)//2
            for pile in piles:
                time_taken += math.ceil(pile/k)
            if time_taken <= h:
                upper_bound = k
            else:
                lower_bound = k+1
        return lower_bound
            




                




        