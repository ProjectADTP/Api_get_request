import requests
import json
# установка URL адреса
url = 'https://api.chucknorris.io/jokes/random'
print('URL запроса:', url)
# Получение ответа от GET-запроса по URL
response = requests.get(url)
# Установка ответа в кодировка 'urf-8'
response.encoding = 'utf-8'
print('Статус-код ответа: ', response.status_code)
# Проверка соответсвия ожидаемого статус-кода с фактическим
assert response.status_code == 200, \
    f'Ожидался статус-код: 200, получен:{response.status_code}'
print('Статус-код корректен')
print('Ответ:\n' + json.dumps(requests.get(url).json(), indent=4, ensure_ascii=False))
