class TwoSum:
    def get_match_indices(self, nums: list[int], target: int) -> None | list[int]:
        # When a solution exist at indices i and j, we have this relation:
        # nums[i] + nums[j] == target. So we can find nums[i] from nums[j]
        # and vice versa. We can say nums[i] and nums[j] sort of complement
        # each other.

        complements: dict[int, int] = {}

        for index, num in enumerate(nums):
            complement_index = complements.get(target - num)
            if complement_index is not None:
                # Solution found.
                return [complement_index, index]

            # Keep track of the complement and its index.
            complements[num] = index

        # No solution found.
        return None
