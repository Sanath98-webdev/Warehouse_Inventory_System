from src.db_connection import get_connection

class ClientManager:
    def get_all_clients(self):
        conn = get_connection()
        if not conn:
            print("Failed to connect to the database.")
            return []
            
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT client_id, company_name, email, shipping_region FROM retail_clients")
            clients = cursor.fetchall()
            return clients
        except Exception as e:
            print(f"Error fetching clients: {e}")
            return []
        finally:
            cursor.close()
            conn.close()