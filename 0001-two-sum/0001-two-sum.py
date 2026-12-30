class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        seen = {}  # Dictionary to store value: index
        
        for i, num in enumerate(nums):
            complement = target - num
            
            # Check if the needed number has already been seen
            if complement in seen:
                return [seen[complement], i]
            
            # Store the current number and its index
            seen[num] = i