class BestTimeToBuyAndSellStockTest:
    def get_maximum_profit(self, prices: list[int]) -> int:
        max_profit = 0

        price_to_buy = prices[0]
        for price in prices:
            current_profit = price - price_to_buy

            if current_profit > max_profit:
                # We made profit, and it's our best so far.
                max_profit = current_profit
            elif current_profit < 0:
                # No profit made. But the price is our cheapest so far.
                price_to_buy = price

        return max_profit
