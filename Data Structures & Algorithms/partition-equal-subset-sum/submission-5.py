class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2:
            return False
        dp = set()
        dp.add(0)
        target = sum(nums)//2
        for i in range(len(nums)):
            newDP = set()
            for t in dp:
                if t + nums[i] == target:
                    return True
                if t + nums[i] < target:
                    newDP.add(t + nums[i])
                newDP.add(t)
            dp = newDP
        return False