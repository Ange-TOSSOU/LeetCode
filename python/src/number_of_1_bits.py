class NumberOf1Bits:
    def hamming_weight(self, n: int) -> int:
        count_1_bits = 0
        while n > 0:
            if n % 2 == 1:
                count_1_bits += 1

            n >>= 1  # n //= 2

        return count_1_bits
