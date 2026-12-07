import sqlite3


def get_connection():
    return sqlite3.connect("test_data.db")


def test_total_user_count():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM users")
    count = cur.fetchone()[0]
    conn.close()
    assert count == 5


def test_active_users_count():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM users WHERE status = 'active'")
    count = cur.fetchone()[0]
    conn.close()
    assert count == 2


def test_specific_user_email():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT email FROM users WHERE id = 1")
    email = cur.fetchone()[0]
    conn.close()
    assert email == "standard_user@saucedemo.com"
