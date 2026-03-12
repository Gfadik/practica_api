from fastapi import FastAPI
import sqlite3

app = FastAPI()

@app.get("/")
async def get_friends():
    # Подключаемся к базе данных
    connection = sqlite3.connect('TelephoneBook.db')
    cursor = connection.cursor()

    # Выполняем запрос
    cursor.execute('SELECT ID, FIOFriends, email, telephone FROM Friends')
    users = cursor.fetchall()

    # Закрываем соединение
    connection.close()

    # Формируем список словарей для удобства
    friends_list = []
    for user in users:
        friends_list.append({
            "ID": user[0],
            "FIOFriends": user[1],
            "email": user[2],
            "telephone": user[3]
        })

    return {"Friends": friends_list}