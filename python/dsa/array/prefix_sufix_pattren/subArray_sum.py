# 560. Subarray Sum Equals K
# Solved
# Medium
# Topics
# premium lock icon
# Companies
# Hint
# Given an array of integers nums and an integer k, return the total number of subarrays whose sum equals to k.

# A subarray is a contiguous non-empty sequence of elements within an array.


# Example 1:

# Input: nums = [1,1,1], k = 2
# Output: 2
# Example 2:

# Input: nums = [1,2,3], k = 3
# Output: 2


# Constraints:


# 1 <= nums.length <= 2 * 104
# -1000 <= nums[i] <= 1000
# -107 <= k <= 107
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # so thsi can be done from prefix some and the hashmap method
        prefix_sum = {0: 1}  # initialize with the 0 : 1 , so even 0 will appear always
        result = 0
        curr_sum = 0
        for i in range(len(nums)):
            curr_sum += nums[i]
            complement = curr_sum - k
            if complement in prefix_sum:
                result += prefix_sum[complement]
            prefix_sum[curr_sum] = prefix_sum.get(curr_sum, 0) + 1
            #  #meanign is dict.get(key, default)
            #  else u can write like this
            #   if curr_sum in prefix_sum:
            #    prefix_sum[curr_sum] +=1
            #   else:
            #    prefix_sum[curr_sum] =1
        return result
