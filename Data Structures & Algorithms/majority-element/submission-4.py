from typing import *
class Solution:
    def majorityElement(self, nums: List[int]) -> int:                
        x = 0
        for num in nums:
            if x == 0:
                sol = num
                x = 1
            else:
                if sol == num:
                    x += 1
                else:
                    x -= 1
        return sol



        