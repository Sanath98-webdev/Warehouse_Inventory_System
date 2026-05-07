from src.db_connection import get_connection
class Admin:
    def __init__(self,username,password):
        self.username=username
        self.password=password
    def login(self):
        conn=get_connection()
        cursor=conn.cursor()
        cursor.execute("SELECT * FROM Admins WHERE username=%s AND password=%s",(self.username,self.password))
        return cursor.fetchone()
    def add_product(self,item_name,category,initial_stock,threshold):
        conn=get_connection()
        if not conn:
            print("Failed to connect to the database.")
            return
        cursor=conn.cursor()
        try:
            cursor.execute("INSERT INTO Products (item_name,category,stock_quantity,reorder_threshold) VALUES (?,?,?,?)",(item_name,category,initial_stock,threshold))
            conn.commit()
            return "Product added successfully."
        except Exception as e:
            return f"Error occurred while adding product: {e}"
        finally:
            cursor.close()
            conn.close()
    def update_stock(self,item_id,new_stock):
        conn=get_connection()
        if not conn:
            print("Failed to connect to the database.")
            return
        cursor=conn.cursor()
        try:
            cursor.execute("UPDATE Products SET stock_quantity=? WHERE product_id=?",(new_stock,item_id))
            conn.commit()
            return "Stock updated successfully."
        except Exception as e:
            return f"Error occurred while updating stock: {e}"
        finally:
            cursor.close()
            conn.close()
    def generate_master_report(self):
        conn=get_connection()
        if not conn:
            print("Failed to connect to the database.")
            return
        cursor=conn.cursor()
        query="""SELECT po.order_id,rc.company_name,p.item_name,po.quantity,po.order_date
                FROM purchase_orders po
                JOIN retail_clients rc ON po.client_id=rc.client_id
                JOIN products p ON po.product_id=p.product_id
                ORDER BY po.order_id ASC"""
        cursor.execute(query)
        report=cursor.fetchall()
        cursor.close()
        conn.close()
        return report

                   