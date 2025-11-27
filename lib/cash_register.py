class CashRegister:
    """
    A Cash Register class that tracks items, calculates totals, 
    applies discounts, and manages transactions.
    """
    
    def __init__(self, discount=0):
        """
        Initialize a new Cash Register instance.
        
        Args:
            discount (int): The discount percentage (e.g., 20 for 20% off)
        """
        self.discount = discount
        self.total = 0
        self.items = []
        self.last_transaction = 0
    
    def add_item(self, title, price, quantity=1):
        """
        Add an item to the cash register.
        
        Args:
            title (str): The name of the item
            price (float): The price of a single item
            quantity (int): How many of this item to add (default: 1)
        """
        # Calculate the total cost for this transaction
        item_total = price * quantity
        
        # Update the register's total
        self.total += item_total
        
        # Add the item to the items list (once for each quantity)
        for _ in range(quantity):
            self.items.append(title)
        
        # Store this transaction amount so we can void it later if needed
        self.last_transaction = item_total
    
    def apply_discount(self):
        """
        Apply the discount to the total price and print a message.
        """
        if self.discount == 0:
            print("There is no discount to apply.")
        else:
            # Apply the discount to the total (discount is a percentage)
            self.total = self.total * (1 - self.discount / 100)
            
            # Convert to integer for display (as tests expect)
            total_as_int = int(self.total)
            
            print(f"After the discount, the total comes to ${total_as_int}.")
    
    def void_last_transaction(self):
        """
        Void the last transaction by subtracting it from the total.
        """
        self.total -= self.last_transaction
        
        # Reset last_transaction to 0 after voiding
        self.last_transaction = 0


# Example usage demonstrating all features:
if __name__ == "__main__":
    # Create a cash register with no discount
    register = CashRegister()
    print(f"Initial total: ${register.total}")
    
    # Add some items
    register.add_item("Apple", 1.50, 3)
    print(f"After adding 3 apples: ${register.total}")
    print(f"Items: {register.items}")
    
    register.add_item("Banana", 0.75, 2)
    print(f"After adding 2 bananas: ${register.total}")
    print(f"Items: {register.items}")
    
    # Try to apply discount (should fail - no discount set)
    register.apply_discount()
    
    # Create a register with a 20% discount
    print("\n--- New Register with 20% Discount ---")
    discount_register = CashRegister(discount=20)
    discount_register.add_item("Shirt", 50.00)
    discount_register.add_item("Pants", 75.00)
    print(f"Total before discount: ${discount_register.total}")
    discount_register.apply_discount()
    print(f"Total after discount: ${discount_register.total}")
    
    # Void last transaction
    print("\n--- Voiding Last Transaction ---")
    test_register = CashRegister()
    test_register.add_item("Book", 10.00)
    test_register.add_item("Pen", 2.00)
    print(f"Total: ${test_register.total}")
    test_register.void_last_transaction()
    print(f"After voiding last transaction: ${test_register.total}")