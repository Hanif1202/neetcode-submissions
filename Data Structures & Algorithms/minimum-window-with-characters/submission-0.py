from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(s) < len(t):
            return ""

        need = Counter(t)          
        required = len(need)       
        window = {}
        formed = 0                 

        left = 0
        best_len = float("inf")
        best = (0, 0)

        for right, ch in enumerate(s):
            window[ch] = window.get(ch, 0) + 1
            if ch in need and window[ch] == need[ch]:
                formed += 1


            while formed == required:
                if right - left + 1 < best_len:
                    best_len = right - left + 1
                    best = (left, right)

                out = s[left]
                window[out] -= 1
                if out in need and window[out] < need[out]:
                    formed -= 1
                left += 1

        return "" if best_len == float("inf") else s[best[0]:best[1] + 1]
        










        



        

            


        