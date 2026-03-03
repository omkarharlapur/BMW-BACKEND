# import sqlite3

# def get_connection():
#     conn=sqlite3.connect('test.db')
#     conn.row_factory=sqlite3.Row
#     return conn

# def create_users_table():
#     conn=get_connection()
#     conn.execute("""
#                     create table if not exists users(
#                  id integer primary key autoincrement,
#                  username text Unique,
#                  password text)""")
#     conn.commit()
#     conn.close()

import sqlite3

def get_connection():
    conn=sqlite3.connect("test.db")
    conn.row_factory=sqlite3.Row
    return conn

def create_table():
    conn=get_connection()
    conn.execute( """ 
                create table if not exists users(
                 id integer primary key autoincrement,
                 username text unique,
                 password text)""" )
    conn.commit()
    conn.close()

