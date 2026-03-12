import requests

response = requests.get("http://127.0.0.1:8000/")
myapi = response.json()

# Получаем список друзей
friends_list = myapi["Friends"]

# Выводим все данные по каждому другу
for friend in friends_list:
    print(f"ID: {friend['ID']}")
    print(f"ФИО: {friend['FIOFriends']}")
    print(f"Email: {friend['email']}")
    print(f"Телефон: {friend['telephone']}")
    print("-" * 30)