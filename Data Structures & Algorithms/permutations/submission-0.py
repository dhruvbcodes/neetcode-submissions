class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        res = []
        nums.sort()

        def sub(curr, visited):

            if len(curr) == len(nums):
                res.append(curr.copy())
                return None
            
            for i in range(len(nums)):
                            
                if nums[i] not in visited:
                    curr.append(nums[i])
                    visited.add(nums[i])
                    sub(curr, visited)
                
                    curr.pop()
                    visited.remove(nums[i])
        
        sub([], set())
            
        return res

