class Solution:
    """
    maximum profit:
    check all the prices, find max profit
    - all prices are equal? return 0
    - prices smaller than the previous one? return 0 
    - empty list?

    """
    def maxProfit(self, prices: List[int]) -> int:
        #iterate thru list

        #initiate maxprice var and prev min price before selling
        maxPrice = 0
        minPrice = prices[0]

        for price in prices:
            if price > minPrice:
                maxPrice += (price - minPrice)
                minPrice = price
            if price < minPrice:
                minPrice = price

        return maxPrice
        