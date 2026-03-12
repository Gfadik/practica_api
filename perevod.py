import requests

# Ваш API-ключ
api_key = "7f47324"

# Предопределенные списки фильмов, сериалов и жанров
film_options = ["Inception", "The Matrix", "Interstellar"]
series_options = ["Breaking Bad", "Stranger Things", "The Crown"]
genre_options = ["Action", "Drama", "Sci-Fi", "Comedy"]

# Функция для получения данных о фильме или сериале
def get_movie_info(title):
    url = f"http://www.omdbapi.com/?t={title}&apikey={api_key}&plot=full"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        if data["Response"] == "True":
            return data
        else:
            print(f"Ошибка: {data['Error']}")
    else:
        print("Не удалось подключиться к API.")
    return None

# Выбор фильмов из списка
print("Выберите фильмы из списка:")
for idx, title in enumerate(film_options, 1):
    print(f"{idx}. {title}")
film_choices = input("Введите номера фильмов через запятую (например, 1,3): ")
film_indices = [int(i.strip()) - 1 for i in film_choices.split(',') if i.strip().isdigit() and 0 <= int(i.strip()) - 1 < len(film_options)]
films_info = []

for idx in film_indices:
    title = film_options[idx]
    info = get_movie_info(title)
    if info:
        films_info.append(info)

# Вывод информации о выбранных фильмах
for film in films_info:
    print(f"\n--- Информация о '{film['Title']}' ---")
    print(f"Год: {film['Year']}")
    print(f"Жанр: {film['Genre']}")
    print(f"Рейтинг: {film['imdbRating']}")
    print(f"Дата выхода: {film.get('Released', 'N/A')}")
    print(f"Описание: {film['Plot']}")

# Выбор сериалов
print("\nВыберите сериал из списка:")
for idx, title in enumerate(series_options, 1):
    print(f"{idx}. {title}")
series_choice = input("Введите номер сериала: ")
series_idx = int(series_choice.strip()) - 1
series_info = get_movie_info(series_options[series_idx])
if series_info:
    print(f"\n--- Информация о сериале '{series_info['Title']}' ---")
    print(f"Год: {series_info['Year']}")
    print(f"Жанр: {series_info['Genre']}")
    print(f"Рейтинг: {series_info['imdbRating']}")
    print(f"Дата выхода: {series_info.get('Released', 'N/A')}")
    print(f"Описание: {series_info['Plot']}")

# Выбор жанра для фильтрации
print("\nДоступные жанры для фильтрации:")
for idx, genre in enumerate(genre_options, 1):
    print(f"{idx}. {genre}")
genre_choice = input("Введите номер жанра для фильтрации: ")
genre_idx = int(genre_choice.strip()) - 1
if 0 <= genre_idx < len(genre_options):
    selected_genre = genre_options[genre_idx].lower()
    print(f"\nФильмы по жанру '{genre_options[genre_idx]}':")
    filtered_films = []

    for film in films_info:
        genres = [g.strip().lower() for g in film['Genre'].split(',')]
        if selected_genre in genres:
            filtered_films.append(film)

    if filtered_films:
        for film in filtered_films:
            print(f"\n--- {film['Title']} ---")
            print(f"Год: {film['Year']}")
            print(f"Рейтинг: {film['imdbRating']}")
            print(f"Дата выхода: {film.get('Released', 'N/A')}")
    else:
        print("Нет фильмов по выбранному жанру.")
else:
    print("Некорректный выбор жанра.")

# Ввод страницы (не реализована, так как API OMDb не поддерживает пагинацию)
page = input("\nВведите номер страницы (оставьте пустым, так как пагинация не поддерживается): ")
if page:
    print(f"Пагинация не поддерживается в OMDb API.")