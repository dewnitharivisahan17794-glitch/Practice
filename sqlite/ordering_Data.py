import sqlite3

connect = sqlite3.connect(r"C:\Users\USER\OneDrive\Documents\GitHub\Practice\sqlite\Customer.db")
c = connect.cursor()

# ordering by 

c.execute("SELECT rowid, * FROM customer ORDER BY rowid ASC")
items = c.fetchall()
for item in items:
    print(item)

print("\n")

c.execute("SELECT rowid, * FROM customer ORDER BY rowid DESC")
items = c.fetchall()
for item in items:
    print(item)

#ASC	Ascending (Default)
#DESC	Descending

print("\n")

c.execute("SELECT rowid, * FROM customer ORDER BY Last_name ASC")
items = c.fetchall()
for item in items:
    print(item)

print("\n")

c.execute("SELECT rowid, * FROM customer ORDER BY Last_name DESC")
items = c.fetchall()
for item in items:
    print(item)

#limiting output

print("\n LIMITING OUTPUT\n")

c.execute("SELECT rowid, * FROM customer ORDER BY rowid ASC LIMIT 2")
items = c.fetchall()
for item in items:
    print(item)

print("\n")

c.execute("SELECT rowid, * FROM customer ORDER BY rowid DESC LIMIT 3")
items = c.fetchall()
for item in items:
    print(item)

#ASC	Ascending (Default)
#DESC	Descending

print("\n")

c.execute("SELECT rowid, * FROM customer ORDER BY Last_name ASC LIMIT 4")
items = c.fetchall()
for item in items:
    print(item)

print("\n")

c.execute("SELECT rowid, * FROM customer ORDER BY Last_name DESC LIMIT 1")
items = c.fetchall()
for item in items:
    print(item)

connect.commit()
connect.close()