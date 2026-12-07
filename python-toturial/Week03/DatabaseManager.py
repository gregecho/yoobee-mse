import sqlite3
from Student import Student

"""
Class for database operations
Implementation based on what we implement last week for BookManagement
"""
class DatabaseManager:
    def __init__(self, db_name="example.db"):
        self.db_name = db_name
        self._create_table()
        
    def _connect(self):
        conn = sqlite3.connect(self.db_name)
        conn.row_factory = sqlite3.Row
        return conn
    
    def _create_table(self):
        print(f"Initializing database...")
        with self._connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS students (
                    id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL,
                    address TEXT NOT NULL,
                    age INTEGER NOT NULL
                )
            """)
            print(f"Initialize database completed")

    
    def add(self, student: Student) -> Student:
        """Add a new student and returns its ID."""
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO students (name, address, age) VALUES(?, ?, ?)", (student.name, student.address, student.age))
            student.id = cursor.lastrowid
            return student
        
    def remove(self, name: str) -> int:
        """Remove a student by its name"""
        if name is None:
            return 0
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute("""DELETE FROM students WHERE name like ?""", (name,))
            return cursor.rowcount
        
    def search(self, name: str) -> list[Student]:
        """Search student by its name and return list of students"""
        if name is None:
            return []
        with self._connect() as conn:
            cursor = conn.cursor()
            name_pattern = f"%{name.strip()}%"
            # A 1-element tuple needs a trailing comma: (name_pattern,).
            cursor.execute("SELECT * FROM students WHERE name like ?", (name_pattern,))
            return [
                Student(
                    id=row["id"],
                    name=row["name"],
                    age=row["age"],
                    address=row["address"]
                )
                for row in cursor.fetchall()
            ]
            
    def update(self, student:Student) -> bool:
        """Updates an existing database record."""
        if student.id is None:
            raise ValueError("Cannot update an Student without ID.")
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE students SET name = ?, age = ?, address = ? WHERE id = ?",
                (student.name, student.age, student.address, student.id)
            )
            return cursor.rowcount > 0
        

            