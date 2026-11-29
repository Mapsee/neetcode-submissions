class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        if nums == []:
            return []
        
        n = len(nums)

        ans = 2 * n * [0]
        for i in range(len(ans)):
            ans[i] = nums[(i % n)]

        return ans
        