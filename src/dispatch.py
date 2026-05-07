from tkinter import INSERT

from src.db_connection import get_connection
from src.db_connection import get_connection

class Orderdispatch:
    def create_order(self, client_id, product_id, order_quantity):
        conn = get_connection()
        if not conn:
            print("Failed to connect to the database.")
            return     
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT item_name, stock_quantity FROM Products WHERE product_id=?", (product_id,))
            product = cursor.fetchone()
            if not client_id:
                return f"Order Failed: Client ID {client_id} does not exist in our database!"
            cursor.execute("SELECT item_name, stock_quantity FROM Products WHERE product_id=?", (product_id,))
            product = cursor.fetchone()
            if not product_id:
                return f"Order Failed: Product ID {product_id} does not exist."
            if not product:
                return "Product not found."
            item_name = product['item_name']
            current_stock = product['stock_quantity']
            if order_quantity > current_stock:
                return f"Insufficient stock! We only have {current_stock} '{item_name}' available."
            new_stock = current_stock - order_quantity
            cursor.execute("UPDATE Products SET stock_quantity=? WHERE product_id=?", (new_stock, product_id))
            cursor.execute("INSERT INTO purchase_orders (client_id, product_id, quantity) VALUES (?, ?, ?)", (client_id, product_id, order_quantity))
            conn.commit()
            return f"Order created successfully! Dispatched {order_quantity}x '{item_name}'. Remaining stock: {new_stock}"
        except Exception as e:
            print(f"Error creating order: {e}")
            return "Failed to create order."
        finally:
            cursor.close()
            conn.close()

