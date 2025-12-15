import sqlite3

DB_NAME = 'Oort_database.db'

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    #cursor.execute("DROP TABLE IF EXISTS files")
    #conn.commit()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT,
            password TEXT NOT NULL
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS files (
            id INTEGER PRIMARY KEY,
            user_id INTEGER UNIQUE,  
            name TEXT,   
            x INTEGER, 
            y INTEGER,    
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    """)
    conn.commit()
    conn.close()

#PASSWORD HASHING
#def has_password(password: str) -> str:
    #return hashlib.sha256(password.encode('utf-8')).hexdigest()


#===============================================
# USER INFO TABLE
#===============================================

def save_user(username, password):
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("""INSERT INTO users (username, password) 
                       VALUES (?, ?)
                       """, (username, password))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        #username already exists
        return False
    finally:
        conn.close()

def show_users():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT username, password FROM users")
    users = cursor.fetchall()
    conn.close()

    if not users:
        print("Database is empty")
    else:
        print("=== Users in database ===")
        for user in users:
            print(f"username: {user[0]}, Password: {user[1]}")

def delete_user(username):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE username=?", (username,))
    conn.commit()
    conn.close()
    print(f"User '{username}'deleted.")

def check_user(username, password):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username =? AND password =?", (username, password))
    result = cursor.fetchone()
    conn.close()
    return result is not None

#===============================================
# COORDINATE TABLE
#===============================================

def save_coords(file_id, x,y):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
                   INSERT INTO files (user_id, x, y) 
                   VALUES (?, ?, ?)
                   ON CONFLICT(user_id) DO UPDATE SET x=excluded.x, y=excluded.y 
                   """, (file_id, x,y))
    conn.commit()
    conn.close()

def get_coords(file_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT x, y FROM files WHERE user_id=?",(file_id,))
    result = cursor.fetchone()
    conn.close()
    return result
    

def show_coords():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT x, y FROM files")
    file = cursor.fetchall()
    conn.close()

    if not file:
        print("no coords grabbed")
    else:
        print("=== coords in database ===")
        for files in file:
            print(f"coords:({files[0]},{files[1]})")

#===============================================
# FILE NAME TABLE
#===============================================

def save_name(file_id, name):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
                    INSERT INTO files (user_id, name)
                    VALUES (?,?)
                   ON CONFLICT(user_id) DO UPDATE SET
                   name = excluded.name
                    """, (file_id, name))
    conn.commit()
    conn.close()

def get_name(file_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM files WHERE user_id=?",(file_id,))
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else None

def show_names():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM files")
    name = cursor.fetchall()
    conn.close()

    if not name:
        print("no names grabbed")
    else:
        print("=== names in database ===")
        for names in name:
            print(f"names:({names})")










# def create_file(file_id, path):
#     conn = sqlite3.connect(DB_NAME)
#     cursor = conn.cursor()
#     cursor.execute("""
#                     INSERT INTO files (user_id, path, x, y, name)
#                     VALUES (?,?,50,50,'File')
#                     """,(file_id, path))
#     conn.commit()
#     conn.close

# def gather_files(file_id):
#     conn = sqlite3.connect(DB_NAME)
#     cursor = conn.cursor()
#     cursor.execute("SELECT id, path FROM files WHERE user_id=?",(file_id,))
#     result = cursor.fetchall()
#     conn.close()
#     return result

# def show_files():
#     conn = sqlite3.connect(DB_NAME)
#     cursor = conn.cursor()
#     cursor.execute("SELECT path FROM files")
#     file = cursor.fetchall()
#     conn.close()
#     print("=== Files in database ===")
#     for files in file:
#         if files is None:
#             print("no files grabbed")
#         else:
#             print(f"files:({files})")
