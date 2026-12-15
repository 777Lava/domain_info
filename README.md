# Domain Information

Программа для получения информации о домене через WHOIS и RDAP.

## Что делает программа

Программа позволяет:

- проверить доменное имя;
- получить регистратора;
- узнать дату регистрации и окончания регистрации;
- посмотреть статус домена;
- получить DNS-серверы;
- посмотреть доступную информацию о владельце.

Для доменов `.ru` используется WHOIS, для `.com`, `.net` и `.org` — RDAP.

## Установка

Склонировать репозиторий:

```bash
git clone git@github.com:777Lava/domain_info.git
cd domain_info
```

Создать виртуальное окружение:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

Установить зависимости:

```bash
pip install -r requirements.txt
```

## Запуск

```bash
python main.py
```

После запуска откроется окно программы. Введите домен и нажмите **«Проверить»**.

## Структура

```text
main.py              — запуск программы и интерфейс
rdap.py              — работа с RDAP
whois_client.py      — работа с WHOIS
parser.py            — обработка данных RDAP
utils.py             — вспомогательные функции
requirements.txt     — зависимости
```

## Используемые технологии

- Python
- Tkinter
- WHOIS
- RDAP
- Requests
- python-whois
