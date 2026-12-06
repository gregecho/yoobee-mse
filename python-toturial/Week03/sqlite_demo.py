import sqlite3

conn = sqlite3.connect("example.db")
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL
    )
               """)

try:
    cursor.execute("ALTER TABLE USERS ADD COLUMN phone TEXT")
except sqlite3.OperationalError:
    pass  # Column already existscursor.execute("ALTER TABLE USERS ADD COLUMN email TEXT")

try:
    cursor.execute("ALTER TABLE USERS ADD COLUMN email TEXT")
except sqlite3.OperationalError:
    pass  # Column already exists

try:
    cursor.execute("ALTER TABLE USERS ADD COLUMN address TEXT")
except sqlite3.OperationalError:
    pass  # Column already exists

users = [
    ("Mia Cheng", "Albany, Auckland","021 123 4567", "mia.cheng@example.com"),
    ("John Smith", "Wellington, New Zealand","021 987 6543", "john.smith@example.com"),
    ("Jane Doe", "Christchurch, New Zealand","021 555 1234", "jane.doe@example.com"),
    ("Alice Johnson", "Dunedin, New Zealand","021 111 2222", "alice.johnson@example.com")
]

cursor.executemany("INSERT INTO users (name, address, phone, email) VALUES (?, ?, ?, ?)", users)
cursor.execute("SELECT name, address, phone, email FROM users")
for row in cursor.fetchall():
    print(row)

sql = "SELECT * FROM USERS WHERE NAME='Mia Cheng'"
cursor.execute(sql)
print(cursor.fetchone())

conn.commit()
conn.close()