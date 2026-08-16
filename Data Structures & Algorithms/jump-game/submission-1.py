class Solution:
    def canJump(self, nums: List[int]) -> bool:
        '''
        如果 i 可以到一個已知能到終點的位置，那 i 本身也變成一個能到終點的位置。」

這其實是一種很常見的 Greedy 思維：不找完整路徑，只維護目前足以代表答案的資訊
        '''
        n = len(nums)
        goal = n - 1
        for i in range(n-2,-1,-1):
            if i + nums[i] >= goal:
                goal = i
        return goal ==0