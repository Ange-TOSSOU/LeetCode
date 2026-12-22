class ValidParentheses:
    def is_valid(self, s: str) -> bool:
        # Create a mapping between close brackets and their corresponding
        # open ones.
        brackets_mapping_close_to_open = {")": "(", "}": "{", "]": "["}

        brackets: list[str] = []
        for bracket in s:
            if bracket in brackets_mapping_close_to_open:
                # It's a close bracket.
                try:
                    # Check if this bracket close the most recent open
                    # bracket added to the stack (brackets).
                    last_bracket = brackets.pop()
                    if last_bracket != brackets_mapping_close_to_open[bracket]:
                        return False
                except IndexError:
                    # The stack (brackets) was empty.
                    return False
            else:
                brackets.append(bracket)

        # At this point, if the stack is not empty, that means there's still
        # at least one open bracket not closed.
        return not brackets
