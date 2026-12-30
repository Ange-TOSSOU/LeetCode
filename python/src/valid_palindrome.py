class ValidPalindrome:
    def is_palindrome(self, s: str) -> bool:
        s = s.lower()

        i, j = 0, len(s) - 1
        while i < j:
            # Ignore non alphanumeric characters.
            if not s[i].isalnum():
                i += 1
                continue

            if not s[j].isalnum():
                j -= 1
                continue

            # Check reading from left is the same than reading from right.
            if s[i] != s[j]:
                return False

            i += 1
            j -= 1

        return True
