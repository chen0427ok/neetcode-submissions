class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # 枚舉i 將題目變成two sum , 並且要避免duplicate answer 的問題
        # 記得先想要不要sort, 因為不需要回傳index 所以可以sort
        nums.sort()
        n = len(nums)
        ans = []
        for i in range(n-2):
            if i > 0 and nums[i] == nums[i-1]: continue
            j = i + 1
            k = n - 1
            while j < k :
                sum = nums[i] + nums[j] + nums[k]
                
                if sum < 0 :
                    j += 1
                elif sum > 0:
                    k -= 1
                else:
                    ans.append([nums[i],nums[j],nums[k]])
                    j += 1
                    while j < k and nums[j] == nums[j-1]:
                        j += 1
                    k -= 1
                    while j < k and nums[k] == nums[k+1]:
                        k -= 1
        return ans