import sqlite3

# Подключение к базе данных
connection = sqlite3.connect('TelephoneBook.db')
cursor = connection.cursor()

# Создаем таблицу, если еще не существует
cursor.execute('''
CREATE TABLE IF NOT EXISTS Friends (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    FIOFriends TEXT,
    email TEXT,
    telephone TEXT
)
''')

# Вставляем тестовые данные
cursor.execute("INSERT INTO Friends (FIOFriends, email, telephone) VALUES (?, ?, ?)",
               ('Иван Иванов', 'ivan@example.com', '+79991112233'))
cursor.execute("INSERT INTO Friends (FIOFriends, email, telephone) VALUES (?, ?, ?)",
               ('Петр Петров', 'petr@example.com', '+79994445566'))

# Сохраняем изменения
connection.commit()

# Получение и вывод всех записей
cursor.execute("SELECT * FROM Friends")
rows = cursor.fetchall()

print("Записи в базе данных:")
for row in rows:
    print(f"ID: {row[0]}, ФИО: {row[1]}, Email: {row[2]}, Телефон: {row[3]}")

# Закрываем соединение
connection.close()