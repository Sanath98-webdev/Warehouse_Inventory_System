import sys 
from src.inventory import Product 
from src.dispatch import Orderdispatch
from src.admin import Admin
from src.client import ClientManager

# Warehouse Inventory Management Console Application
def admin_panel():
    """The Admin panel for managers access only."""
    username = input("Enter Admin Username: ")
    password = input("Enter Admin Password: ")   
    # For simplicity, we use hardcoded credentials. In a real application, this should be securely stored and hashed. 
    if password != "admin123":
        print("Access Denied. Incorrect password.")
        return
    admin = Admin(username, password)
    
    while True:
        print("\n" + "*"*40)
        print("ADMIN CONTROL PANEL")
        print("*"*40)
        print("1. Add New Product to Catalog")
        print("2. View Master Transaction Ledger")
        print("3. Return to Main Menu")
        print("*"*40)
        
        choice = input("Enter your choice: ")
        
        if choice == '1':
            print("\n--- ADD NEW PRODUCT ---")
            try:
                name = input("Enter Item Name: ")
                category = input("Enter Category: ")
                stock = int(input("Enter Initial Stock Quantity: "))
                threshold = int(input("Enter Reorder Threshold: "))
                
                result = admin.add_product(name, category, stock, threshold)
                print(result)
            except ValueError:
                print("Invalid input! Stock and Threshold must be numbers.")
                
        elif choice == '2':
            print("\n--- MASTER LEDGER ---")
            records = admin.generate_master_report()
            if records:
                for r in records:
                    print(f"Order #{r['order_id']} | {r['company_name']} bought {r['quantity']}x {r['item_name']} on {r['order_date']}")
            else:
                print("No orders found in the system.")
                
        elif choice == '3':
            print("Returning to main menu...")
            break
        else:
            print("Invalid choice.")

def main_menu():
    """The standard menu for warehouse workers."""
    inventory = Product()
    dispatcher = Orderdispatch()
    
    while True:
        print("\n" + "="*40)
        print("WAREHOUSE MANAGEMENT SYSTEM")
        print("="*40)
        print("1. View Current Inventory")
        print("2. View Retail Clients")
        print("3. Update Stock Quantity")
        print("4. Dispatch an Order")
        print("5. Admin Panel (Managers Only)")
        print("6. Exit System")
        print("="*40)
        
        choice = input("Enter your choice: ")
        
        if choice == '1':
            print("\n--- CURRENT INVENTORY ---")
            items = inventory.get_inventory()
            if items:
                for i in items:
                    print(f"ID: {i[0]} | {i[1]} | Stock: {i[2]}")
            else:
                print("No items found.")
        elif choice == '2':
            print("\n--- RETAIL CLIENTS ---")
            client_manager = ClientManager()
            clients = client_manager.get_all_clients()
            if clients:
                for c in clients:
                    print(f"ID: {c[0]} | {c[1]} | Email: {c[2]} | Region: {c[3]}")
            else:
                print("No clients found.")       
        elif choice == '3':
            print("\n--- UPDATE INVENTORY ---")
            try:
                product_id = int(input("Enter Product ID: "))
                quantity = int(input("Enter New Total Quantity: "))
                result = inventory.update_inventory(product_id, quantity)
                print(result)
            except ValueError:
                print("Invalid input! Please enter numbers only.")
                
        elif choice == '4':
            print("\n--- DISPATCH ORDER ---")
            try:
                client_id = int(input("Enter Client ID: "))
                product_id = int(input("Enter Product ID: "))
                quantity = int(input("Enter Quantity to Order: "))
                
                result = dispatcher.create_order(client_id, product_id, quantity)
                print(result)
            except ValueError:
                print("Invalid input! Please enter numbers only.")
        elif choice=='5':
            admin_panel()       
        elif choice == '6':
            print("Exiting system")
            sys.exit()
        elif choice=='admin':
            admin_panel()
        else:
            print("Invalid choice. Please select a number from 1 to 6.")

if __name__ == "__main__":
    main_menu()