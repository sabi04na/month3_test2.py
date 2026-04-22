# SQL-запрос для создания таблицы покупок
shopping_items_table = """
    CREATE TABLE IF NOT EXISTS shopping_items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        items TEXT NOT NULL,
        completed INTEGER DEFAULT 0,
        quantity INTEGER DEFAULT 1
    )
"""

# Create - создание записи
insert_item = 'INSERT INTO shopping_items (items) VALUES (?)'
select_items = 'SELECT * FROM shopping_items'
select_items_completed = 'SELECT * FROM shopping_items WHERE completed = 1'
select_items_uncompleted = 'SELECT * FROM shopping_items WHERE completed = 0'

# Update - Обновить запись
update_item = 'UPDATE shopping_items SET items = ? WHERE id = ?'
# Дополнительно для обновления статуса (куплено/не куплено) (нужно для чекбокса)
update_item_status = 'UPDATE shopping_items SET completed = ? WHERE id = ?'

# Delete - Удаление записи
delete_item = 'DELETE FROM shopping_items WHERE id = ?'