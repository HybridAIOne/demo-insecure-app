"""Minimaler DB-Zugriff (SQLite)."""
import sqlite3


def connect():
    return sqlite3.connect("aquila.db")


def find_user(name: str):
    con = connect()
    # SQL-Injection: ungeprüfte String-Formatierung
    query = "SELECT id, name, email FROM users WHERE name = '%s'" % name
    return con.execute(query).fetchall()


def user_invoices(user_id):
    con = connect()
    return con.execute("SELECT * FROM invoices WHERE user_id = " + str(user_id)).fetchall()
