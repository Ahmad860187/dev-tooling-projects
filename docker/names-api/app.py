#!/usr/bin/python
import sqlite3
from flask import Flask, jsonify

# users added to the database the first time the app runs
users = [
    ("Karim Haddad", "karim.haddad@example.com", "70123456", "Bliss Street, Beirut", "Lebanon"),
    ("Lina Khoury", "lina.khoury@example.com", "71234567", "Hamra Street, Beirut", "Lebanon"),
    ("Rami Saad", "rami.saad@example.com", "76345678", "Verdun Street, Beirut", "Lebanon"),
    ("Maya Nassar", "maya.nassar@example.com", "03456789", "Riad El Solh Street, Saida", "Lebanon"),
    ("Omar Fares", "omar.fares@example.com", "81567890", "Main Street, Jounieh", "Lebanon"),
]


def connect_to_db():
    conn = sqlite3.connect('database.db')
    return conn


def create_db_table():
    try:
        conn = connect_to_db()
        conn.execute('''
            CREATE TABLE users (
                user_id INTEGER PRIMARY KEY NOT NULL,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                phone TEXT NOT NULL,
                address TEXT NOT NULL,
                country TEXT NOT NULL
            );
        ''')
        conn.executemany("INSERT INTO users (name, email, phone, address, country) VALUES (?, ?, ?, ?, ?)", users)
        conn.commit()
        print("User table created successfully")
    except Exception:
        print("User table creation failed - Maybe table already exists")
    finally:
        conn.close()


def get_users():
    names = []
    try:
        conn = connect_to_db()
        cur = conn.cursor()
        cur.execute("SELECT name FROM users")
        rows = cur.fetchall()

        for row in rows:
            names.append(row[0])
    except Exception:
        names = []
    finally:
        conn.close()

    return names


app = Flask(__name__)


@app.route('/get_users', methods=['GET'])
def api_get_users():
    return jsonify(get_users())


if __name__ == "__main__":
    create_db_table()
    app.run(host="0.0.0.0", port=3000)
