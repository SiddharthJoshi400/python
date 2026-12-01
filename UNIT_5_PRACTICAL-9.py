#9. Write a program to connect Python with a MySQL database and execute SQL queries.
import mysql.connector

# Establish connection to MySQL server
conn = mysql.connector.connect(
    host="localhost",
    user="root",          # Replace with your MySQL username
    password="password",  # Replace with your MySQL password
    database="college"    # Make sure this database exists in MySQL
)

cur = conn.cursor()

# Create table (Using INT and VARCHAR for MySQL)
cur.execute("""
    CREATE TABLE IF NOT EXISTS students (
        roll_no INT, 
        name VARCHAR(50), 
        course VARCHAR(20)
    )
""")

# Insert records
cur.execute("INSERT INTO students VALUES (108, 'siddharth_joshi', 'M.C.A')")
cur.execute("INSERT INTO students VALUES (109, 'mitesh', 'M.C.A')")

conn.commit()
print("Data inserted successfully")

cur.close()
conn.close()
