class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        curr_max = nums[0]
        curr_min = nums[0]
        result = nums[0]

        for num in nums[1:]:
            temp_max = max(
                num,
                num * curr_max,
                num * curr_min
            )

            curr_min = min(
                num,
                num * curr_max,
                num * curr_min
            )

            curr_max = temp_max
            result = max(result, curr_max)

        return result