import sqlite3
import bcrypt

DATABASE_NAME = "users.db"




def connect_db():
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fullname TEXT NOT NULL,
        username TEXT UNIQUE NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password BLOB NOT NULL
    )
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS detection_history(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL,
        pose_name TEXT NOT NULL,
        confidence REAL NOT NULL,
        detected_at TEXT NOT NULL
        )
    """)

    cursor.execute("""
CREATE TABLE IF NOT EXISTS practice_sessions(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    start_time TEXT,
    end_time TEXT,
    duration INTEGER,
    session_date TEXT
)
""")
    conn.commit()
    return conn, cursor


def register_user(fullname, username, email, password):

    conn, cursor = connect_db()

    cursor.execute(
        "SELECT * FROM users WHERE username=? OR email=?",
        (username, email)
    )

    user = cursor.fetchone()

    if user:
        conn.close()
        return False

    hashed_password = bcrypt.hashpw(
        password.encode('utf-8'),
        bcrypt.gensalt()
    )

    cursor.execute("""
    INSERT INTO users(fullname, username, email, password)
    VALUES(?,?,?,?)
    """, (fullname, username, email, hashed_password))

    conn.commit()
    conn.close()

    return True

    
    

def login_user(username, password):

    conn, cursor = connect_db()

    cursor.execute(
        "SELECT password FROM users WHERE username=?",
        (username,)
    )

    user = cursor.fetchone()

    conn.close()

    if user is None:
        return False

    stored_password = user[0]

    return bcrypt.checkpw(
        password.encode('utf-8'),
        stored_password
    )


def get_user(username):

    conn, cursor = connect_db()

    cursor.execute(
        "SELECT fullname,email FROM users WHERE username=?",
        (username,)
    )

    data = cursor.fetchone()

    conn.close()

    return data

