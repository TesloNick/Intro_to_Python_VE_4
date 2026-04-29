#!/usr/bin/env python3
import sys
import time
import urllib.request
from bs4 import BeautifulSoup

def get_financial_data(ticker, field):
    # Имитируем браузер, чтобы избежать блокировки (404/403)
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.9',
        'Referer': 'https://finance.yahoo.com'
    }
    url = f"https://finance.yahoo.com/quote/{ticker}/financials"
    #       https://finance.yahoo.com/quote/MSFT/financials/
    # Пауза по условию задачи
    #time.sleep(5)
    # ПРОВЕРКА для ex04 -> head -n 15 profiling-sleep.txt
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req) as response:
            if response.status != 200:
                raise Exception(f"URL-адрес для тикера '{ticker}' не существует.")
            html_content = response.read()
    except Exception:
        # Если сервер вернул 404 или 403, urllib сразу кинет исключение
        raise Exception(f"URL-адрес для тикера '{ticker}' не существует.")

    soup = BeautifulSoup(html_content, 'html.parser')

    # ДОПОЛНИТЕЛЬНАЯ ПРОВЕРКА (из-за перенаправления yahoo):
    # Проверяем заголовок окна (тег <title>)
    page_title = soup.title.string if soup.title else ""
    # Ищем на странице характерную фразу "Symbols similar to"
    if "Symbol Lookup" in page_title or soup.find(string=lambda t: t and f"Symbols similar to '{ticker}'" in t):
        raise Exception(f"URL-адрес для тикера '{ticker}' не существует.")

    # Резервная проверка: если на странице нет основного заголовка h1 с названием компании
    if not soup.find('h1'):
        raise Exception(f"URL-адрес для тикера '{ticker}' не существует.")

    # Ищем строку, в которой содержится название нужного поля
    # В новой верстке Yahoo данные часто лежат в div с ролью 'row' или таблицах
    target_row = None
    for row in soup.find_all('div', {'class': 'row'}):
        title_div = row.find('div', title=field)
        if not title_div:
            title_div = row.find(string=field)

        if title_div:
            target_row = row
            break

    if not target_row:
        raise Exception(f"Поле '{field}' не найдено в таблице.")

    all_divs = target_row.find_all('div')
    values = []
    for d in all_divs:
        val = d.get_text(strip=True)
        # Условие: текст не пустой и это не само название поля (Total Revenue)
        if val and val != field:
            values.append(val)

    return (field, *values)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Запуск: ./financial.py 'TICKER' 'Field Name'")
        sys.exit(1)

    try:
        result = get_financial_data(sys.argv[1], sys.argv[2])
        print(result)
    except Exception as e:
        print(e)
        sys.exit(1)
