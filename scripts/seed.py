"""Legt Demo-Nutzer an."""
from app import db


def main():
    con = db.connect()
    con.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT, email TEXT)")
    con.execute("INSERT INTO users (name, email) VALUES ('alice', 'alice@example.com')")
    con.commit()


if __name__ == "__main__":
    main()
