class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:

        res = []
        nums.sort()

        def sub(i, curr):

            if i >= len(nums):
                res.append(curr.copy())
                return None
            
            curr.append(nums[i])
            sub(i+1, curr)
            curr.pop()
            while i + 1 < len(nums) and nums[i] == nums[i + 1]:
                i += 1

            sub(i+1, curr)
        
        sub(0, [])
        return res


        