import sqlite3
from config import path_db
from db import queries 

def init_db():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.shopping_items_table)
    conn.commit()
    conn.close()

def add_item(item):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.insert_item,(item, ))
    conn.commit()
    item_id = cursor.lastrowid
    conn.close()
    return item_id

def update_item(item_id, new_item):
    conn = sqlite3.connect(path_db)
    cursor = conn.cersor()
    cursor.execute(queries.update_item, (new_item, item_id))
    conn.commit()
    conn.close()

def update_item_status(item_id, is_completed):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    completed = 1 if is_completed else 0
    cursor.execute(queries.update_item_status, (completed, item_id))
    conn.commit()
    conn.close()

def delete_item(item_id):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.delete_item, (item_id,))
    conn.commit()
    conn.close()

def get_items(filter_type):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()

    if filter_type == 'all':
        cursor.execute(queries.select_items)
    elif filter_type == 'completed':
        cursor.execute(queries.select_items_completed)
    elif filter_type == 'uncompleted':
        cursor.execute(queries.select_items_uncompleted)

    items = cursor.fetchall()
    conn.close()
    return items

def count_completed_items():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM shopping_items WHERE completed = 1")
    count = cursor.fetchone()[0]
    conn.close()
    return count
