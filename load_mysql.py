from getpass import getpass
import pandas as pd
import mysql.connector

data = pd.read_csv("cleaned_sales.csv")

connection = mysql.connector.connect(
    host="localhost", user="sales_user",
    password=getpass("Database password: "), database="sales_db"
)
cursor = connection.cursor()

# Load
cursor.executemany(
    "REPLACE INTO sales VALUES (%s, %s, %s, %s)",
    data.astype(object).values.tolist()
)
connection.commit()

cursor.execute("SELECT * FROM sales")
for row in cursor.fetchall():
    print(*row, sep=" | ")
connection.close()