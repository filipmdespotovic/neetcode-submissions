
class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        upis = -1
        k = 0
        for i in range(0, len(nums)):
            if nums[i] != val:
                if upis != -1:
                    nums[upis] = nums[i]
                    upis += 1
            else:
                k += 1
                if upis == -1:
                    upis = i
        return len(nums) - k