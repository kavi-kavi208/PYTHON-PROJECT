import sqlite3

# Connect to database
connection = sqlite3.connect("college.db")

# Create cursor
cursor = connection.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY,
    name TEXT,
    department TEXT,
    marks INTEGER
)
""")

# Insert 5 records
students = [
    (1, "Arun", "AI&DS", 85),
    (2, "Priya", "CSE", 90),
    (3, "Kavin", "IT", 78),
    (4, "Divya", "ECE", 88),
    (5, "Rahul", "AI&DS", 92)
]

cursor.executemany(
    "INSERT OR REPLACE INTO students VALUES (?, ?, ?, ?)",
    students
)

# Save records
connection.commit()

print("5 Records Inserted Successfully!")

# Retrieve records
cursor.execute("SELECT * FROM students")

records = cursor.fetchall()

print("\nSTUDENT DETAILS")

for row in records:
    print(row)

# Close connection
connection.close()