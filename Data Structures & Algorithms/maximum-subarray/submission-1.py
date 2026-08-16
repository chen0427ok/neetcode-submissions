class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        '''
        dp[i] = 以 nums[i] 結尾的 maximum subarray sum
        Kadane's Algorithm 的核心其實就是：負的 prefix 沒有保留價值
        dp[i] = max(nums[i],dp[i-1]+nums[i])
        一維 DP + 狀態壓縮

Kadane's Algorithm 可以把它看成「Maximum Subarray 這個問題的最佳化 DP 解法」。
        '''
        current_sum = nums[0]
        max_sum = nums[0]

        for i in range(1, len(nums)):
            current_sum = max(
                nums[i],
                current_sum + nums[i]
            )

            max_sum = max(max_sum, current_sum)

        return max_sum