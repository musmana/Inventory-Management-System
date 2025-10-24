class InventoryManagementSystem:
    def __init__(self):
        self.products = {}
    
    def add_product(self):
        """Add a new product to the inventory"""
        print("\n" + "="*40)
        print("          ADD NEW PRODUCT")
        print("="*40)
        
        try:
            product_id = int(input("Enter Product ID: "))
        except ValueError:
            print("❌ Error: Product ID must be a number!")
            return
        
        # Check if product ID already exists
        if product_id in self.products:
            print(f"❌ Error: Product with ID {product_id} already exists!")
            return
        
        name = input("Enter Product Name: ").strip()
        
        try:
            price = float(input("Enter Product Price: $"))
        except ValueError:
            print("❌ Error: Price must be a number!")
            return
        
        try:
            quantity = int(input("Enter Product Quantity: "))
        except ValueError:
            print("❌ Error: Quantity must be a whole number!")
            return
        
        # Validate input
        if not name:
            print("❌ Error: Product name cannot be empty!")
            return
        
        if price <= 0:
            print("❌ Error: Price must be greater than 0!")
            return
        
        if quantity < 0:
            print("❌ Error: Quantity cannot be negative!")
            return
        
        # Add product to dictionary
        self.products[product_id] = {
            'name': name,
            'price': price,
            'quantity': quantity
        }
        
        print(f"✅ Product '{name}' added successfully!")
        print(f"   ID: {product_id}, Price: ${price:.2f}, Quantity: {quantity}")
    
    def update_product(self):
        """Update existing product information"""
        print("\n" + "="*40)
        print("          UPDATE PRODUCT")
        print("="*40)
        
        try:
            product_id = int(input("Enter Product ID to update: "))
        except ValueError:
            print("❌ Error: Product ID must be a number!")
            return
        
        # Check if product exists
        if product_id not in self.products:
            print(f"❌ Error: Product with ID {product_id} not found!")
            return
        
        product = self.products[product_id]
        print(f"\nCurrent product details:")
        print(f"Name: {product['name']}")
        print(f"Price: ${product['price']:.2f}")
        print(f"Quantity: {product['quantity']}")
        
        print("\nWhat would you like to update?")
        print("1. Update Price")
        print("2. Update Quantity")
        print("3. Update Both Price and Quantity")
        print("4. Update All Details (Name, Price, Quantity)")
        
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice == '1':
            try:
                new_price = float(input("Enter new price: $"))
                if new_price > 0:
                    product['price'] = new_price
                    print(f"✅ Price updated to ${new_price:.2f}!")
                else:
                    print("❌ Error: Price must be greater than 0!")
            except ValueError:
                print("❌ Error: Price must be a number!")
        
        elif choice == '2':
            try:
                new_quantity = int(input("Enter new quantity: "))
                if new_quantity >= 0:
                    product['quantity'] = new_quantity
                    print(f"✅ Quantity updated to {new_quantity}!")
                else:
                    print("❌ Error: Quantity cannot be negative!")
            except ValueError:
                print("❌ Error: Quantity must be a whole number!")
        
        elif choice == '3':
            try:
                new_price = float(input("Enter new price: $"))
                new_quantity = int(input("Enter new quantity: "))
                
                if new_price > 0 and new_quantity >= 0:
                    product['price'] = new_price
                    product['quantity'] = new_quantity
                    print("✅ Price and quantity updated successfully!")
                else:
                    print("❌ Error: Price must be > 0 and quantity cannot be negative!")
            except ValueError:
                print("❌ Error: Please enter valid numbers!")
        
        elif choice == '4':
            name = input("Enter new product name: ").strip()
            try:
                price = float(input("Enter new price: $"))
                quantity = int(input("Enter new quantity: "))
                
                if not name:
                    print("❌ Error: Product name cannot be empty!")
                    return
                
                if price <= 0:
                    print("❌ Error: Price must be greater than 0!")
                    return
                
                if quantity < 0:
                    print("❌ Error: Quantity cannot be negative!")
                    return
                
                product['name'] = name
                product['price'] = price
                product['quantity'] = quantity
                print("✅ All product details updated successfully!")
            except ValueError:
                print("❌ Error: Please enter valid numbers for price and quantity!")
        
        else:
            print("❌ Invalid choice!")
    
    def remove_product(self):
        """Remove a product from the inventory"""
        print("\n" + "="*40)
        print("          REMOVE PRODUCT")
        print("="*40)
        
        try:
            product_id = int(input("Enter Product ID to remove: "))
        except ValueError:
            print("❌ Error: Product ID must be a number!")
            return
        
        # Check if product exists
        if product_id not in self.products:
            print(f"❌ Error: Product with ID {product_id} not found!")
            return
        
        # Confirm deletion
        product_name = self.products[product_id]['name']
        print(f"\nProduct to be removed:")
        print(f"ID: {product_id}")
        print(f"Name: {product_name}")
        print(f"Price: ${self.products[product_id]['price']:.2f}")
        print(f"Quantity: {self.products[product_id]['quantity']}")
        
        confirm = input(f"\nAre you sure you want to remove '{product_name}'? (y/n): ").strip().lower()
        
        if confirm == 'y' or confirm == 'yes':
            del self.products[product_id]
            print(f"✅ Product '{product_name}' removed successfully!")
        else:
            print("ℹ️  Removal cancelled.")
    
    def display_all_products(self):
        """Display all products in the inventory"""
        print("\n" + "="*60)
        print("                    ALL PRODUCTS IN INVENTORY")
        print("="*60)
        
        if not self.products:
            print("📭 No products in the inventory.")
            return
        
        # Display header
        print(f"{'ID':<8} {'Product Name':<20} {'Price':<12} {'Quantity':<10} {'Status':<10}")
        print("-" * 60)
        
        total_value = 0
        # Iterate through the dictionary and display each product
        for product_id, details in self.products.items():
            status = "In Stock" if details['quantity'] > 0 else "Out of Stock"
            value = details['price'] * details['quantity']
            total_value += value
            
            print(f"{product_id:<8} {details['name']:<20} ${details['price']:<11.2f} {details['quantity']:<10} {status:<10}")
        
        print("-" * 60)
        print(f"Total Inventory Value: ${total_value:.2f}")
    
    def search_product(self):
        """Search for a product by ID or Name"""
        print("\n" + "="*40)
        print("          SEARCH PRODUCT")
        print("="*40)
        
        print("Search by:")
        print("1. Product ID")
        print("2. Product Name")
        
        choice = input("Enter your choice (1-2): ").strip()
        
        if choice == '1':
            try:
                product_id = int(input("Enter Product ID to search: "))
                if product_id in self.products:
                    product = self.products[product_id]
                    self._display_product_details(product_id, product)
                else:
                    print(f"❌ Product with ID {product_id} not found!")
            except ValueError:
                print("❌ Error: Product ID must be a number!")
        
        elif choice == '2':
            search_name = input("Enter product name to search: ").strip().lower()
            found_products = []
            
            # Search through all products
            for product_id, details in self.products.items():
                if search_name in details['name'].lower():
                    found_products.append((product_id, details))
            
            if found_products:
                print(f"\n🔍 Found {len(found_products)} product(s):")
                for product_id, product in found_products:
                    self._display_product_details(product_id, product)
            else:
                print(f"❌ No products found with name containing '{search_name}'")
        
        else:
            print("❌ Invalid choice!")
    
    def _display_product_details(self, product_id, product):
        """Helper method to display product details"""
        print(f"\n📦 Product Details:")
        print(f"   ID: {product_id}")
        print(f"   Name: {product['name']}")
        print(f"   Price: ${product['price']:.2f}")
        print(f"   Quantity: {product['quantity']}")
        status = "In Stock" if product['quantity'] > 0 else "Out of Stock"
        print(f"   Status: {status}")
        if product['quantity'] > 0:
            value = product['price'] * product['quantity']
            print(f"   Total Value: ${value:.2f}")
    
    def display_low_stock(self):
        """Display products with low stock (quantity < 5)"""
        print("\n" + "="*50)
        print("          LOW STOCK ALERT")
        print("="*50)
        
        low_stock_products = {}
        
        # Find products with low stock
        for product_id, details in self.products.items():
            if details['quantity'] < 5:
                low_stock_products[product_id] = details
        
        if not low_stock_products:
            print("✅ All products have sufficient stock!")
            return
        
        print("⚠️  The following products are running low on stock:")
        print(f"{'ID':<8} {'Product Name':<20} {'Quantity':<10}")
        print("-" * 40)
        
        for product_id, details in low_stock_products.items():
            print(f"{product_id:<8} {details['name']:<20} {details['quantity']:<10}")
    
    def display_inventory_stats(self):
        """Display inventory statistics"""
        print("\n" + "="*40)
        print("          INVENTORY STATISTICS")
        print("="*40)
        
        if not self.products:
            print("No products in inventory.")
            return
        
        total_products = len(self.products)
        total_quantity = sum(details['quantity'] for details in self.products.values())
        total_value = sum(details['price'] * details['quantity'] for details in self.products.values())
        
        # Find most and least expensive products
        most_expensive = max(self.products.items(), key=lambda x: x[1]['price'])
        least_expensive = min(self.products.items(), key=lambda x: x[1]['price'])
        
        # Find highest and lowest quantity products
        highest_quantity = max(self.products.items(), key=lambda x: x[1]['quantity'])
        lowest_quantity = min(self.products.items(), key=lambda x: x[1]['quantity'])
        
        print(f"Total Products: {total_products}")
        print(f"Total Quantity: {total_quantity}")
        print(f"Total Inventory Value: ${total_value:.2f}")
        print(f"\nMost Expensive: {most_expensive[1]['name']} (${most_expensive[1]['price']:.2f})")
        print(f"Least Expensive: {least_expensive[1]['name']} (${least_expensive[1]['price']:.2f})")
        print(f"Highest Stock: {highest_quantity[1]['name']} ({highest_quantity[1]['quantity']} units)")
        print(f"Lowest Stock: {lowest_quantity[1]['name']} ({lowest_quantity[1]['quantity']} units)")
    
    def run(self):
        """Main program loop"""
        print("="*60)
        print("        INVENTORY MANAGEMENT SYSTEM")
        print("="*60)
        
        while True:
            print("\n📋 MAIN MENU:")
            print("1. ➕ Add Product")
            print("2. ✏️  Update Product")
            print("3. 🗑️  Remove Product")
            print("4. 📊 Display All Products")
            print("5. 🔍 Search Product")
            print("6. 📉 Low Stock Alert")
            print("7. 📈 Inventory Statistics")
            print("8. 🚪 Exit")
            
            choice = input("\nEnter your choice (1-8): ").strip()
            
            if choice == '1':
                self.add_product()
            elif choice == '2':
                self.update_product()
            elif choice == '3':
                self.remove_product()
            elif choice == '4':
                self.display_all_products()
            elif choice == '5':
                self.search_product()
            elif choice == '6':
                self.display_low_stock()
            elif choice == '7':
                self.display_inventory_stats()
            elif choice == '8':
                print("\n" + "="*50)
                print("   Thank you for using Inventory Management System!")
                print("="*50)
                break
            else:
                print("❌ Invalid choice! Please enter a number between 1-8.")

# Create and run the inventory system
if __name__ == "__main__":
    inventory = InventoryManagementSystem()
    inventory.run()