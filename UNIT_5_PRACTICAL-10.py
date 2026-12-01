# 10. Write a program to retrieve database records using fetchone, fetchmany and fetchall methods.
import mysql.connector

# Establish connection to MySQL server
conn = mysql.connector.connect(
    host="localhost",
    user="root",          # Replace with your MySQL username
    password="password",  # Replace with your MySQL password
    database="college"    # Ensure you are using the correct database name
)

cur = conn.cursor()

# 1. Using fetchone() to fetch a single record
cur.execute("SELECT * FROM students")
print("fetchone() :", cur.fetchone())

# 2. Using fetchmany() to fetch a specified number of records
cur.execute("SELECT * FROM students")
print("fetchmany(2) :", cur.fetchmany(2))

# 3. Using fetchall() to fetch all remaining records
cur.execute("SELECT * FROM students")
print("fetchall() :", cur.fetchall())

# Close cursor and connection
cur.close()
conn.close()
