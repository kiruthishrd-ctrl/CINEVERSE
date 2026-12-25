import sqlite3
import pandas as pd


DATABASE = "user_data.db"


# DATABASE INITIALIZATION

def initialize_database():

    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS preferences (
        title TEXT PRIMARY KEY,
        rating INTEGER
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS watchlist (
        title TEXT PRIMARY KEY,
        date_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    connection.commit()
    connection.close()


# SAVE USER PREFERENCE

def save_preference(title, rating):

    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute("""
    INSERT OR REPLACE INTO preferences
    (title, rating)
    VALUES (?, ?)
    """, (title, rating))

    connection.commit()
    connection.close()


# GET USER PREFERENCES

def get_preferences():

    connection = sqlite3.connect(DATABASE)

    data = pd.read_sql_query(
        "SELECT * FROM preferences",
        connection
    )

    connection.close()

    return data


# ADD TO WATCHLIST

def add_to_watchlist(title):

    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute("""
    INSERT OR IGNORE INTO watchlist (title)
    VALUES (?)
    """, (title,))

    connection.commit()
    connection.close()


# GET WATCHLIST

def get_watchlist():

    connection = sqlite3.connect(DATABASE)

    data = pd.read_sql_query(
        "SELECT * FROM watchlist ORDER BY date_added DESC",
        connection
    )

    connection.close()

    return data


# REMOVE FROM WATCHLIST

def remove_from_watchlist(title):

    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM watchlist WHERE title = ?",
        (title,)
    )

    connection.commit()
    connection.close()