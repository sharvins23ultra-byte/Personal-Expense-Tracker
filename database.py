import sqlite3

DATABASE_NAME = "expenses.db"


def create_database():
    try:
        connection = sqlite3.connect(DATABASE_NAME)

        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                description TEXT,
                date TEXT NOT NULL
            )
        """)

        connection.commit()
        connection.close()

        print("Database created successfully!")

    except sqlite3.Error as error:
        print("Database error:", error)


if __name__ == "__main__":
    create_database()