import sqlite3
import pandas as pd

conn = sqlite3.connect('orders.sqlite')
print("database connected")

conn.execute('''
CREATE TABLE IF NOT EXISTS ORDERS(
    ID INTEGER PRIMARY KEY,
    CUSTOMER TEXT,
    PRODUCT TEXT,
    PRICE REAL,
    QUANTITY INTEGER
)
''')

print ("Table created")

conn.execute("INSERT INTO ORDERS (CUSTOMER, PRODUCT, PRICE, QUANTITY) VALUES ('RAHIM', 'Laptop', 50000, 1)") 
conn.execute("INSERT INTO ORDERS (CUSTOMER, PRODUCT, PRICE, QUANTITY) VALUES ('karim', 'mouse', 500, 2)") 
conn.execute("INSERT INTO ORDERS (CUSTOMER, PRODUCT, PRICE, QUANTITY) VALUES ('aisha', 'keyboard', 1500, 1)") 
conn.commit()
print ("Data inserted successfully")

expensive = pd.read_sql("SELECT * FROM ORDERS WHERE PRICE > 1000", conn)
print("/nExpensive Orders")
print(expensive)

sorted_data= pd.read_sql("SELECT * FROM ORDERS ORDER BY PRICE DESC", conn)
print("/nOrders sorted by price")
print(sorted_data)