from database import get_connection

connection = get_connection()
cursor = connection.cursor()
cursor.execute("SELECT name, price, scraped_at FROM products LIMIT 10")
for row in cursor.fetchall():
    print(row)
connection.close()