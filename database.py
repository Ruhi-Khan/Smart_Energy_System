import sqlite3
import bcrypt

def create_connection():
    return sqlite3.connect("energy_system.db")

def create_tables():
    conn = create_connection()
    cursor = conn.cursor()

    # USERS TABLE
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT,
            role TEXT
        )
    """)

    # BILLS TABLE
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bills (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            room TEXT,
            month TEXT,
            units REAL,
            cost_per_unit REAL,
            total_bill REAL
        )
    """)

    conn.commit()
    conn.close()


# ---------------- USER FUNCTIONS ----------------

def register_user(username, password, role="user"):
    conn = create_connection()
    cursor = conn.cursor()

    hashed_pw = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

    try:
        cursor.execute(
            "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
            (username, hashed_pw, role)
        )
        conn.commit()
        success = True
    except:
        success = False

    conn.close()
    return success


def login_user(username, password):
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT password, role FROM users WHERE username = ?", (username,))
    data = cursor.fetchone()

    conn.close()

    if data:
        stored_pw, role = data
        if bcrypt.checkpw(password.encode(), stored_pw):
            return role
    return None


# ---------------- BILL FUNCTIONS ----------------

def insert_bill(username, room, month, units, cost_per_unit, total_bill):
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO bills (username, room, month, units, cost_per_unit, total_bill)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (username, room, month, units, cost_per_unit, total_bill))

    conn.commit()
    conn.close()

def get_user_bills(username):
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM bills WHERE username = ?", (username,))
    data = cursor.fetchall()

    conn.close()
    return data