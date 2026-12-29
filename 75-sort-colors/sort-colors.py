class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # Selection sort:

        # pos=0
        # while pos<len(nums)-1:
        #     min=pos
        #     for i in range(pos+1,len(nums)):
        #         if nums[min]>nums[i]:
        #             min=i
        #     nums[min],nums[pos]=nums[pos],nums[min]
        #     pos+=1
        # return nums
        
        # Three pointer
        low = 0
        mid = 0
        high = len(nums) - 1

        while mid <= high:

            if nums[mid] == 0:
                nums[low], nums[mid] = nums[mid], nums[low]
                low += 1
                mid += 1

            elif nums[mid] == 1:
                mid += 1

            else:
                nums[mid], nums[high] = nums[high], nums[mid]
                high -= 1 

                