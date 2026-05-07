from src.db_connection import get_connection

class Product:
    def get_inventory(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT product_id, item_name, stock_quantity FROM Products")
        inventory = cursor.fetchall()
        conn.close()
        return inventory
    def update_inventory(self, product_id, quantity):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE Products SET stock_quantity = ? WHERE product_id = ?", (quantity, product_id))
        conn.commit()
        conn.close()
        return "Inventory Updated Successfully"
if __name__ == "__main__":
    print("\nWAREHOUSE INVENTORY SYSTEM")
    choice = int(input("Enter your choice:\n1. View Inventory\n2. Update Inventory\n> "))
    if choice == 1:
        manager = Product()
        items = manager.get_inventory()
        for i in items:
            print(f"Product ID: {i[0]} | Product Name: {i[1]} | Quantity: {i[2]}")
            
    elif choice == 2:
        try:
            product_id = int(input("Enter Product ID: "))
            quantity = int(input("Enter New Quantity: "))
            manager = Product()
            result = manager.update_inventory(product_id, quantity)
            print(result)
        except ValueError:
            print("Invalid input! Please enter numbers for ID and Quantity.")
    else:
        print("Invalid Choice")


