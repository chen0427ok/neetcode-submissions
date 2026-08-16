class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        '''
        dp[i] = 以 nums[i] 結尾的 maximum subarray sum
        Kadane's Algorithm 的核心其實就是：負的 prefix 沒有保留價值
        '''
        n = len(nums)
        dp = [0] * (n)
        dp[0] = nums[0]
        for i in range(1,n):
            dp[i] = max(nums[i],dp[i-1]+nums[i])
        
        return max(dp)