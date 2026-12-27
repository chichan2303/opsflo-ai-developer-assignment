
import sqlite3
import os


# Database location
DB_FOLDER = "database"
DB_PATH = os.path.join(DB_FOLDER, "maintenance.db")


def create_database():

    # Create database folder if it does not exist
    os.makedirs(DB_FOLDER, exist_ok=True)

    # Connect to SQLite database
    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    # Create maintenance complaints table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS maintenance_complaints (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            complaint TEXT NOT NULL,
            category TEXT NOT NULL,
            priority TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()

    print("Database and table created successfully!")


def insert_complaint(complaint, category, priority, created_at):

    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO maintenance_complaints
        (complaint, category, priority, created_at)
        VALUES (?, ?, ?, ?)
    """, (complaint, category, priority, created_at))

    connection.commit()
    connection.close()

    print("Complaint saved to SQLite database successfully!")


def get_all_complaints():

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM maintenance_complaints
    """)

    records = cursor.fetchall()

    connection.close()

    return records
