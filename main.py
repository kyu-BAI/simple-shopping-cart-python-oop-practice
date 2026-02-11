class Product:
    def __init__(self, name, price, exp_date):
        self.name = name
        self.price = price
        self.exp_date = exp_date

    
    def __str__(self):
        return f"{self.name.ljust(15)} | ${self.price:>7.2f} | Expires: {self.exp_date}"

class Cart:
    def __init__(self, customer_name):
        self.customer_name = customer_name
        self.products = []  
        self.total = 0.0

    def add_products_loop(self):
        print(f"\n--- Welcome to the Shop, {self.customer_name}! ---")
        while True:
            action = input("\nAdd an item? (Enter 'y' to add, 'x' to stop): ").lower()
            if action == 'x':
                break
            elif action == 'y':
                name = input("Product Name: ")
                try:
                    price = float(input("Price: "))
                    exp = input("Expiration Date (MM/YY): ")
                    
                  
                    new_item = Product(name, price, exp)
                    
                   
                    self.products.append(new_item)
                    self.total += price
                    print(f"Added {name} successfully!")
                except ValueError:
                    print("Invalid price! Please enter a number.")
            else:
                print("Invalid input.")

class Order:
    def __init__(self, cart_obj):
        
        self.customer = cart_obj.customer_name
        self.final_items = cart_obj.products
        self.grand_total = cart_obj.total

    def generate_receipt(self):
        print(f"\n{'='*40}")
        print(f"OFFICIAL RECEIPT FOR {self.customer.upper()}")
        print(f"{'='*40}")
        
        if not self.final_items:
            print("No items purchased.")
        else:
            for item in self.final_items:
                print(item)
                
        print(f"{'-'*40}")
        print(f"TOTAL AMOUNT DUE: ${self.grand_total:.2f}")
        print(f"{'='*40}")


user_name = input("Enter your name: ")
my_cart = Cart(user_name)
my_cart.add_products_loop()


my_order = Order(my_cart)
my_order.generate_receipt()