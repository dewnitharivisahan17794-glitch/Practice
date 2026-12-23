import sqlite3
connect = sqlite3.connect(r"C:\Users\USER\OneDrive\Documents\GitHub\Practice\sqlite\Customer.db")

cursor = connect.cursor()

#update a record

cursor.execute(""" UPDATE customer SET Last_name = 'fernando' WHERE Last_name = 'weerasekara' """)
cursor.execute("SELECT rowid, * FROM customer")
items = cursor.fetchall()
for item in items:
    print(item)

print('\n')

cursor.execute(""" UPDATE customer SET Last_name = 'brown' WHERE rowid = 1 """)
cursor.execute("SELECT rowid, * FROM customer")
items = cursor.fetchall()
for item in items:
    print(item)

print('\n')

###
data = [('Sam', 'will', 'willsam@gmail.com'), ('roger', 'stella', 'stlroger@gmail.com')]
cursor.executemany("INSERT INTO customer VALUES(?,?,?)", data)
cursor.execute("SELECT rowid, * FROM customer")
items = cursor.fetchall()
for item in items:
    print(item)

print('\n')

#Delete a record

cursor.execute("DELETE FROM customer WHERE rowid = 4")
cursor.execute("SELECT rowid, * FROM customer")
items = cursor.fetchall()
for item in items:
    print(item)

connect.commit()
connect.close()