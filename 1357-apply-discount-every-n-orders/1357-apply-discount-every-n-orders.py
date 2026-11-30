from typing import List

class Cashier:
    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
       
        self.customer_count = 0
       
        self.n = n
       
        self.discount = discount
        
        self.product_price_map = {product_id: price 
                                  for product_id, price in zip(products, prices)}

    def getBill(self, product: List[int], amount: List[int]) -> float:
      
        self.customer_count += 1
      
        discount_percentage = self.discount if self.customer_count % self.n == 0 else 0
      
        total_bill = 0.0
        for product_id, quantity in zip(product, amount):
           
            subtotal = self.product_price_map[product_id] * quantity
           
            total_bill += subtotal - (discount_percentage * subtotal) / 100
          
        return total_bill


