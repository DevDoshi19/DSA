class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        op_hash = {num: i for i, num in enumerate(nums)}

        for u, v in operations:
            idx = op_hash[u]

            nums[idx] = v

            del op_hash[u]
            op_hash[v] = idx

        return nums