import xml.etree.ElementTree as ET
from urllib.request import urlopen

def get_selected_currency_rates():
    # Список валют, которые нужно загрузить
    selected_codes = ['USD', 'EUR', 'GBP', 'JPY']
    url = "https://www.cbr.ru/scripts/XML_daily.asp"
    with urlopen(url, timeout=10) as r:
        tree = ET.parse(r)
        root = tree.getroot()
        currencies = {}
        for valute in root.findall('Valute'):
            char_code = valute.find('CharCode').text
            if char_code in selected_codes:
                name = valute.find('Name').text
                value = valute.find('Value').text.replace(',', '.')
                rate = float(value)
                currencies[char_code] = {
                    'name': name,
                    'rate': rate
                }
        # Добавляем рубли как базовую валюту
        currencies['RUB'] = {
            'name': 'Российский рубль',
            'rate': 1.0
        }
        return currencies

def main():
    currencies = get_selected_currency_rates()

    # Ввод валюты пользователя
    print("Доступные валюты:")
    for code, info in currencies.items():
        print(f"{code} - {info['name']}")
    user_currency_code = input("Введите код валюты, которую у вас есть (например, USD, EUR): ").upper()

    if user_currency_code not in currencies:
        print("Валюта не найдена.")
        return

    # Ввод суммы в валюте пользователя
    amount_str = input(f"Введите сумму в {user_currency_code}: ")
    try:
        amount = float(amount_str)
    except ValueError:
        print("Некорректная сумма.")
        return

    # Предлагаем выбрать валюту для конвертации
    print("В какую валюту вы хотите перевести?")
    for code, info in currencies.items():
        print(f"{code} - {info['name']}")
    target_code = input("Введите код целевой валюты: ").upper()

    if target_code not in currencies:
        print("Целевая валюта не найдена.")
        return

    # Получение курсов
    rate_from = currencies[user_currency_code]['rate']
    rate_to = currencies[target_code]['rate']

    # Конвертация
    amount_in_rubles = amount * rate_from
    converted_amount = amount_in_rubles / rate_to

    print(f"{amount} {user_currency_code} = {converted_amount:.2f} {target_code}")

if __name__ == "__main__":
    main()
