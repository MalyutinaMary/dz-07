import requests

def main():
    url = "https://jsonplaceholder.typicode.com/posts"
    try:
        response = requests.get(url)
        response.raise_for_status()  # Проверка на HTTP ошибки
        posts = response.json()      # Преобразуем ответ в список словарей

        # Выводим первые 5 постов
        for i, post in enumerate(posts[:5], start=1):
            print(f"Пост {i}")
            print(f"Заголовок: {post['title']}")
            print(f"Текст: {post['body']}")
            print("-" * 40)

    except requests.exceptions.RequestException as e:
        print(f"Ошибка при выполнении запроса: {e}")
    except KeyError as e:
        print(f"Ошибка в структуре данных: отсутствует поле {e}")

if __name__ == "__main__":
    main()