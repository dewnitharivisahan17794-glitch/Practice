import sqlite3

#connect = sqlite3.connect(':memory:') for tempory database

connect = sqlite3.connect(r'C:\Users\USER\OneDrive\Documents\GitHub\Practice\sqlite\Customer.db')

# Create A cursor

cursor = connect.cursor()

# create A table

cursor.execute("""CREATE TABLE customer (
First_name text,
Last_name text,
email text
)""")

#By using ;
    # cursor.execute("DROP TABLE customer").
    # we can remove customer table. 

#Datatypes:
#NULL = UNKNOWN OR MISSING DATA
#INTEGER = 1, 2, 3,...
#REAL = 1.56, 4.56,...
#TEXT = 'DEWNITHA',...
#BLOB = IMG, MP3, MP4,...

#Insert 1 record at 1 time

cursor.execute("INSERT INTO customer VALUES ('joe', 'smith', 'joesmith@gmail.com')")

#Insert several records 1 time

many_customer = [
                ('amla', 'weerasekara', 'amlaweerasekara@gmail.com'),
                ('chasindu', 'nimesh', 'chasindu.nimesh@gmail.com'),
                ('will', 'smith', 'willsmith12@gmail.com')
                ]
cursor.executemany("INSERT INTO customer VALUES(?,?,?)",many_customer)

#succesfully comitted
print("Data comitted Succesfully...")

#commit our command
connect.commit()

# close connection
connect.close()