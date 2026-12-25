class MissingNumber:
    def get_missing_number(self, nums: list[int]) -> int:
        n = len(nums)

        # To get the missing number, we can just sum up numbers from 0 to n
        # and then subtract from that sum, sum(nums).
        res = (n * (n + 1)) >> 1  # n * (n + 1) // 2
        for num in nums:
            res -= num

        return res
