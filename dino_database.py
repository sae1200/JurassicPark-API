""" This module is responsible for managing a Local SQLite Database\n
    Author: Sam Ellis | sae1200@rit.edu """
from pathlib import Path
import sqlite3


DB_NAME = Path(__file__).resolve().parent / "jurassicpark.db"


def get_connection():
    """Opens a sqlite3 connection to the database file."""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_database():
    """Creates the table schema for a Dinosaur. Only needs to be run on database setup/creation."""
    conn = get_connection()
    # ======== Init Dinos ========
    conn.execute("""
        CREATE TABLE IF NOT EXISTS dinos (
            dId INTEGER PRIMARY KEY,
            dName TEXT NOT NULL,
            dSpecies TEXT NOT NULL,
            dWeightKg FLOAT NOT NULL CHECK (dWeightKg >= 0)
        )
    """)
    # ======== Init Users ========
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            uId INTEGER PRIMARY KEY,
            uName TEXT NOT NULL UNIQUE,
            uPassHash TEXT NOT NULL,
            uRole TEXT NOT NULL
        )
    """)
    # ======== Init Sessions ========
    conn.execute("""
        CREATE TABLE IF NOT EXISTS sessions (
            sId INTEGER PRIMARY KEY,
            uId INTEGER NOT NULL,
            sHash TEXT NOT NULL UNIQUE,
            sExp INTEGER NOT NULL,
            FOREIGN KEY (uId) REFERENCES users(uId)
        )
    """)
    # ======== Cleanup Connection ========
    conn.commit()
    conn.close()


def seed_database():
    """Clears any existing data, then populates the 'dinos' table with default entries."""
    conn = get_connection()
    # ======== Seed Dinos ========
    conn.execute("DELETE FROM dinos")
    dinos = [
        ("Tabitha", "Tyrannosaurus rex", 6598.10),
        ("Trichael", "Triceratops horridus", 7225.62),
        ("Perry", "Parasaurolophus walkeri", 3228.45),
        ("Stan", "Stegosaurus stenops", 1650.67),
        ("Allison", "Allosaurus fragilis", 1825.94)
    ]
    conn.executemany("""
        INSERT OR IGNORE INTO dinos (dName, dSpecies, dWeightKg)
        VALUES (?, ?, ?)
    """, dinos)
    # ======== Seed Users ========
    conn.execute("DELETE FROM users")
    users = [
        ("Owen Grady", "38EF98FH", "Zookeeper"),
        ("Dr. Ian Malcom", "948GH384", "Admin")
    ]
    conn.executemany("""
        INSERT OR IGNORE INTO users (uName, uPassHash, uRole)
        VALUES (?, ?, ?)
    """, users)
    # ======== Clear Sessions ========
    conn.execute("DELETE FROM sessions")
    # ======== Cleanup Connection ========
    conn.commit()
    conn.close()


def get_all_dinos():
    """Returns all dinosaur records in the 'dinos' table."""
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM dinos"
    ).fetchall()
    conn.close()

    return [dict(row) for row in rows]


def get_dino(dId):
    """Returns a single dinosaur record from the 'dinos' table with matching ID."""
    conn = get_connection()
    row = conn.execute(
        "SELECT * FROM dinos WHERE dId = ?",
        (dId,)
    ).fetchone()
    conn.close()

    return dict(row) if row else None


def add_dino(new_dino):
    """Adds a new dinosaur record to the 'dinos' table, and returns its unique ID."""
    try:
        conn = get_connection()
        cursor = conn.execute(
            """INSERT INTO dinos (dName, dSpecies, dWeightKg)
            VALUES (?, ?, ?)""",
            (new_dino.dName, new_dino.dSpecies, new_dino.dWeightKg)
        )
        conn.commit()

        return cursor.lastrowid

    finally:
        conn.close()


def update_dino(dId, changes):
    """Updates columns for a single dinosaur. Only changed column names are needed."""
    col_names = {"dName", "dSpecies", "dWeightKg"}

    if not get_dino(dId): # does dino exist?
        return False

    if not changes: # are changes present?
        return False

    if not col_names.issuperset(changes.keys()): # are all column names valid?
        raise ValueError("Invalid field provided")

    # Create an UPDATE query, based on column names that need to be changed.
    cols = ", ".join(
        f"{change} = (?)" for change in changes
    )
    query_body = f"UPDATE dinos SET {cols} WHERE dId = (?)"
    query_values = tuple(changes.values()) + (dId,)

    conn = get_connection()
    conn.execute(query_body, query_values)
    conn.commit()
    conn.close()

    return True


def delete_dino(dId):
    """Removes a dinosaur record from the database, from matching ID"""
    if not get_dino(dId): # does dino exist?
        return False

    conn = get_connection()
    conn.execute(
        """DELETE FROM dinos
        WHERE dId = (?)""",
        (dId,)
    )
    conn.commit()
    conn.close()

    return True


def get_all_users():
    """Returns all User records in the 'users' table."""
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM users"
    ).fetchall()
    conn.close()

    return [dict(row) for row in rows]


def get_user_by_id(uId):
    """Returns a single User from the 'users' table with matching ID."""
    conn = get_connection()
    row = conn.execute(
        "SELECT * FROM users WHERE uId = ?",
        (uId,)
    ).fetchone()
    conn.close()

    return dict(row) if row else None


def get_user_by_name(uName):
    """Returns a single User from the 'users' table with matching Username."""
    conn = get_connection()
    row = conn.execute(
        "SELECT * FROM users WHERE uName = ?",
        (uName,)
    ).fetchone()
    conn.close()

    return dict(row) if row else None


# TODO: Make sure username is unique, and somehow implement role selection
def add_user(new_user):
    """Adds a new user to the 'users' table, and returns its unique ID."""
    try:
        conn = get_connection()
        cursor = conn.execute(
            """INSERT INTO users (uName, uPassHash, uRole)
            VALUES (?, ?, ?)""",
            (new_user.uName, new_user.uPassHash, new_user.uRole)
        )
        conn.commit()

        return cursor.lastrowid

    finally:
        conn.close()


def add_session(uId, sHash, sExp):
    """Adds a new session to the 'sessions' table, and returns its unique ID."""
    try:
        conn = get_connection()
        cursor = conn.execute(
            """INSERT INTO sessions (uId, sHash, sExp)
            VALUES (?, ?, ?)""",
            (uId, sHash, sExp)
        )
        conn.commit()

        return cursor.lastrowid

    finally:
        conn.close()


def get_session_by_hash(sHash):
    """Returns a single Session from the 'sessions' table with matching Session Hash."""
    conn = get_connection()
    row = conn.execute(
        "SELECT * FROM sessions WHERE sHash = ?",
        (sHash,)
    ).fetchone()
    conn.close()

    return dict(row) if row else None   


def delete_session(sHash):
    """Removes a sessions from the sessions table, from matching Hash"""
    if not get_session_by_hash(sHash): # does dino exist?
        return False

    conn = get_connection()
    conn.execute(
        """DELETE FROM sessions
        WHERE sHash = (?)""",
        (sHash,)
    )
    conn.commit()
    conn.close()

    return True


def main():
    """Re-initialize and seed the database, clearing any pre-existing data"""
    initialize_database()
    seed_database()

    print("======== Dinos ========")
    dinos = get_all_dinos()
    for dino in dinos:
        print(dino)
    print("======== Users ========")
    users = get_all_users()
    for user in users:
        print(user)
    print("======== Sessions ========")
    print("None")

if __name__ == "__main__":
    main()
