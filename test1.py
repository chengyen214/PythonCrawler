import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="a1031426"
)

print("MySQL 連線成功")

db.close()