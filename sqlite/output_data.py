import sqlite3

connect = sqlite3.connect(r"C:\Users\USER\OneDrive\Documents\GitHub\Practice\sqlite\Customer.db")
c = connect.cursor()

#select all data

c.execute("SELECT * FROM customer")
#c.fetchone(first item in the table) select one
#c.fetchmany(conunt of items enter here!) select many
alldata = c.fetchall() #select all

#print all data
print(alldata)

#result in data
c.execute("SELECT * FROM customer")
print(c.fetchone()[0])
print(c.fetchmany(3)[2]) # 1 row is fetched so, that consider about next 3 rows, and its 2nd item:('will', 'smith', 'willsmith12@gmail.com')

#if you want to consider in 1st row , you have to execute again!

c.execute("SELECT * FROM customer")
print("\n")
items = c.fetchall()
for item in items:
    print(item[0]+' '+ item[1] + '\t\t' + item[2] )

#rowID
c.execute("SELECT rowid, * FROM customer")
print("\n")
items = c.fetchall()
for item in items:
    print(item)

#Search Data

search_by_name = c.execute("SELECT * FROM customer WHERE Last_name ='smith'")
items1 = c.fetchall()
print('\n')
for item1 in items1:
    print(item1)

search_by_keywords = c.execute("SELECT * FROM customer WHERE Last_name LIKE 'sm%'") # % means whatever after/before keywords.
items2 = c.fetchall()
print('\n')
for item2 in items2:
    print(item2)

search_by_keywords2 = c.execute("SELECT * FROM customer WHERE email LIKE '%@gmail.com'")
items3 = c.fetchall()
print('\n')
for item3 in items3:
    print(item3)

connect.commit()
connect.close()
