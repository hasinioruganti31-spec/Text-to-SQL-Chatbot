import sqlite3

# Connect to SQLite database
conn = sqlite3.connect("chatbot.db")

cursor = conn.cursor()

# Create students table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    branch TEXT,
    marks INTEGER,
    city TEXT
)
""")

# Insert sample student records
students = [
    (1, "Ravi", "CSE", 85, "Hyderabad"),
    (2, "Priya", "ECE", 90, "Warangal"),
    (3, "Kiran", "CSE", 75, "Hyderabad"),
    (4, "Sita", "IT", 95, "Vijayawada"),
    (5, "Arjun", "ECE", 65, "Warangal")
]

cursor.executemany("""
INSERT OR IGNORE INTO students
(id, name, branch, marks, city)
VALUES (?, ?, ?, ?, ?)
""", students)

conn.commit()
conn.close()

print("Database created successfully!")
print("Student records inserted successfully!")
