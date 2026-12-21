class ValidAnagram:
    def is_anagram(self, s: str, t: str) -> bool:
        # Count the occurrences of each unique letter in the string s.
        s_letters_occurrences: dict[str, int] = {}
        for letter in s:
            s_letters_occurrences[letter] = s_letters_occurrences.get(letter, 0) + 1

        # When the strings s and t have a letter in common, subtract from
        # the number of occurrences of that letter in s, the number of
        # occurrences of that letter in t.
        for letter in t:
            try:
                s_letters_occurrences[letter] -= 1
                if s_letters_occurrences[letter] < 0:
                    # No need to continue. We know for sure that the strings s
                    # and t don't have the same number of occurrences for that
                    # letter.
                    return False
            except KeyError:
                # No need to continue. We know for sure that the string s
                # doesn't contain that letter.
                return False

        # At this point, we know that the string s contains all the letters in
        # the string t. We need to check that they both have the same number
        # of occurrences for each unique letters in the string s.
        for occurrence in s_letters_occurrences.values():
            if occurrence != 0:
                return False

        return True
