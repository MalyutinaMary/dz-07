import requests

def get_weather(city, api_key):
    url = "http://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric",
        "lang": "ru"
    }
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()

        temp = data["main"]["temp"]
        description = data["weather"][0]["description"]
        return temp, description

    except requests.exceptions.HTTPError as e:
        if response.status_code == 404:
            print("Город не найден. Проверьте название.")
        else:
            print(f"HTTP ошибка: {e}")
    except requests.exceptions.RequestException as e:
        print(f"Ошибка соединения: {e}")
    except KeyError as e:
        print(f"Неожиданный формат ответа: отсутствует поле {e}")

def main():
    api_key = "API_key" # вставить свой
    city = input("Введите название города: ").strip()
    if not city:
        print("Город не введён.")
        return

    result = get_weather(city, api_key)
    if result:
        temp, desc = result
        print(f"\nТекущая погода в городе {city.capitalize()}:")
        print(f"Температура: {temp}°C")
        print(f"Описание: {desc.capitalize()}")

if __name__ == "__main__":
    main()