class ContainsDuplicate:
    def contains_duplicate(self, nums: list[int]) -> bool:
        seen_nums: set[int] = set()

        for num in nums:
            if num in seen_nums:
                # Duplicate value found.
                return True

            seen_nums.add(num)

        # No duplicate value found.
        return False
