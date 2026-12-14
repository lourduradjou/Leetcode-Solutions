class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        left = self.binSearch(nums, target, True)
        right = self.binSearch(nums, target, False)

        return [left, right]
    
    def binSearch(self, nums, target, leftBias):
        leftIndex, rightIndex = 0, len(nums) - 1
        reqIndex = -1

        while leftIndex <= rightIndex:
            middleIndex = (leftIndex + rightIndex) // 2 

            if nums[middleIndex] < target:
                leftIndex = middleIndex + 1
            elif nums[middleIndex] > target:
                rightIndex = middleIndex - 1
            else:
                reqIndex = middleIndex

                if leftBias:
                    rightIndex = middleIndex - 1
                else:
                    leftIndex = middleIndex + 1
        
        return reqIndex