import sqlite3
from config import DATABASE  # импортируем имя базы данных

conn = sqlite3.connect(DATABASE)
cursor = conn.cursor()

table_name = 'projects'
new_column_name = 'photo'
new_column_type = 'TEXT'

try:
    alter_query = f"ALTER TABLE {table_name} ADD COLUMN {new_column_name} {new_column_type}"
    cursor.execute(alter_query)
    print("✅ Столбец 'photo' успешно добавлен в таблицу 'projects'!")
except sqlite3.OperationalError:
    print("⚠️ Столбец 'photo' уже существует, пропускаем добавление.")

# (необязательно) добавим тестовые данные
cursor.execute("UPDATE projects SET photo = 'project_photo.png' WHERE photo IS NULL")

conn.commit()
conn.close()
