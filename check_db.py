
import sqlite3

conn = sqlite3.connect("urls.db")

cursor = conn.cursor()

cursor.execute("SELECT * FROM urls")

records = cursor.fetchall()

print("Saved URLs in Database:")

for record in records:
    print(record)

conn.close()
