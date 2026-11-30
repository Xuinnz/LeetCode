class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.count = n  # who gets the discount
        self.num = 0        # counter of the current customer
        self.disc = discount # percentage of discount
        self.product_hashmap = {}
        for i in range(len(products)):
            self.product_hashmap[products[i]] = prices[i]

    def getBill(self, product: list[int], amount: list[int]) -> float:
        discounted = False
        self.num += 1
        if (self.num % self.count) == 0:
            discounted = True
        total = 0
        for i in range(len(product)):
            total += (self.product_hashmap[product[i]] * amount[i])
        if discounted:
            return total - (total * (self.disc / 100))
        return total

# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
