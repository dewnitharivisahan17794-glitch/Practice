import sqlite3

connect = sqlite3.connect(r"C:\Users\USER\OneDrive\Documents\GitHub\Practice\sqlite\Customer.db")

c= connect.cursor()

#AND represent both conditions must true

c.execute("SELECT * FROM customer WHERE Last_name LIKE 'st%' AND First_name LIKE 'ro%' ")
items = c.fetchall()
for item in items:
    print(item)

print("\n")

#OR represent one of condition must true

c.execute("SELECT * FROM customer WHERE Last_name LIKE 'st%' OR Last_name LIKE 'wi%' ")
items = c.fetchall()
for item in items:
    print(item)

connect.commit()
connect.close()