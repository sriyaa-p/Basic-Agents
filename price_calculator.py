def calculate_discount(price:float, discount_rate:float)->float:
    """Apply a discount rate to a price. Rate should be between 0 and 1."""
    return price * (1 - discount_rate)

def calculate_tax(subtotal:float, tax_rate: float)-> float:
    """Calculate tax amount on a subtotal. Rate should be between 0 and 1."""
    return subtotal*tax_rate

def caculate_shipping(order_total: float, free_shipping_threshold: float=50.0)-> float:
    """Calculate shipping cost. Free shipping on orders at or above the threshold otherwise $5 flat fee"""
    if order_total>=free_shipping_threshold:
        return 0.0
    return 5.00

def calculate_total(price:float, quantity: int, discount_rate: float = 0.0, tax_rate: float=0.06, shipping_threshold: float=50.0) -> float:
    """Calculate the final price for a quantity of items after discount, tax and shipping."""
    subtotal = calculate_discount(price, quantity, discount_rate)
    tax = calculate_tax(subtotal, tax_rate)
    shipping = caculate_shipping(subtotal + tax, shipping_threshold)
    return subtotal + tax + shipping
