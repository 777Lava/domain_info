import tkinter as tk
from tkinter import scrolledtext

from rdap import get_rdap_info
from whois_client import get_whois_info
from parser import parse_domain_info
from utils import clean_domain, validate_domain


# ============================================================
# Цвета
# ============================================================

BG = "#f1f5f9"
WHITE = "#ffffff"
DARK = "#1e293b"
BLUE = "#2563eb"
BLUE_DARK = "#1d4ed8"
TEXT = "#334155"
GRAY = "#64748b"
LIGHT_GRAY = "#e2e8f0"
GREEN = "#16a34a"
RED = "#dc2626"


# ============================================================
# Формирование результата
# ============================================================

def format_info(info):
    text = []

    text.append("ИНФОРМАЦИЯ О ДОМЕНЕ")
    text.append("")
    text.append(f"Домен:              {info.get('domain') or 'не указан'}")
    text.append(f"Регистратор:        {info.get('registrar') or 'не указан'}")
    text.append(f"Дата регистрации:   {info.get('created') or 'не указана'}")
    text.append(f"Дата окончания:     {info.get('expires') or 'не указана'}")

    text.append("")
    text.append("СТАТУС")
    text.append("-" * 55)

    statuses = info.get("status")

    if statuses:
        if isinstance(statuses, str):
            statuses = [statuses]

        for status in statuses:
            text.append(f"• {status}")
    else:
        text.append("• не указан")

    text.append("")
    text.append("DNS-СЕРВЕРЫ")
    text.append("-" * 55)

    nameservers = info.get("nameservers")

    if nameservers:
        if isinstance(nameservers, str):
            nameservers = [nameservers]

        for server in nameservers:
            text.append(f"• {server}")
    else:
        text.append("• не указаны")

    text.append("")
    text.append("ИНФОРМАЦИЯ О ВЛАДЕЛЬЦЕ")
    text.append("-" * 55)

    owner = info.get("owner")

    if owner:
        text.append(str(owner))
    else:
        text.append("Информация скрыта или не опубликована.")

    return "\n".join(text)


# ============================================================
# Вывод результата
# ============================================================

def show_result(text):
    result.delete("1.0", tk.END)
    result.insert("1.0", text)


# ============================================================
# Проверка домена
# ============================================================

def check_domain():
    domain = entry.get().strip()

    if not domain:
        show_result(
            "Введите доменное имя.\n\n"
            "Например:\n"
            "google.com\n"
            "yandex.ru"
        )

        status.config(
            text="● Введите домен",
            fg=RED
        )

        return

    domain = clean_domain(domain)

    if not validate_domain(domain):
        show_result(
            "ОШИБКА\n\n"
            "Некорректное имя домена.\n\n"
            f"Получено: {domain}\n\n"
            "Пример:\n"
            "google.com"
        )

        status.config(
            text="● Некорректный домен",
            fg=RED
        )

        return

    show_result(
        f"Проверка домена\n\n"
        f"{domain}\n\n"
        f"Получение информации..."
    )

    status.config(
        text="● Выполняется запрос...",
        fg=GRAY
    )

    root.update()

    try:
        tld = domain.split(".")[-1].lower()

        if tld == "ru":
            info = get_whois_info(domain)
        else:
            data = get_rdap_info(domain)
            info = parse_domain_info(data)

        show_result(format_info(info))

        status.config(
            text="● Информация получена",
            fg=GREEN
        )

    except ValueError as error:
        show_result(
            "ДОМЕН НЕ НАЙДЕН\n\n"
            f"{error}"
        )

        status.config(
            text="● Домен не найден",
            fg=RED
        )

    except Exception as error:
        show_result(
            "ОШИБКА\n\n"
            "Не удалось получить информацию.\n\n"
            f"Причина: {error}"
        )

        status.config(
            text="● Ошибка подключения",
            fg=RED
        )


# ============================================================
# Очистка
# ============================================================

def clear():
    entry.delete(0, tk.END)

    show_result(
        "Здесь появится информация о домене.\n\n"
        "Введите доменное имя выше\n"
        "и нажмите кнопку «Проверить»."
    )

    status.config(
        text="● Готов к проверке",
        fg=GRAY
    )

    entry.focus()


# ============================================================
# Главное окно
# ============================================================

root = tk.Tk()

root.title("Domain Information")
root.geometry("900x700")
root.minsize(700, 550)

root.configure(bg=BG)


# ============================================================
# HEADER
# ============================================================

header = tk.Frame(
    root,
    bg=DARK,
    height=115
)

header.pack(
    fill="x"
)

header.pack_propagate(False)


tk.Label(
    header,
    text="Domain Information",
    font=("Arial", 25, "bold"),
    fg=WHITE,
    bg=DARK
).pack(
    pady=(25, 4)
)


tk.Label(
    header,
    text="Проверка регистрационной информации домена",
    font=("Arial", 11),
    fg="#cbd5e1",
    bg=DARK
).pack()


# ============================================================
# ОСНОВНАЯ ОБЛАСТЬ
# ============================================================

main = tk.Frame(
    root,
    bg=BG
)

main.pack(
    fill="both",
    expand=True,
    padx=35,
    pady=25
)


# ============================================================
# БЛОК ВВОДА
# ============================================================

input_box = tk.Frame(
    main,
    bg=WHITE,
    highlightbackground=LIGHT_GRAY,
    highlightthickness=1
)

input_box.pack(
    fill="x",
    pady=(0, 20)
)


tk.Label(
    input_box,
    text="Проверка домена",
    font=("Arial", 16, "bold"),
    fg=TEXT,
    bg=WHITE
).pack(
    anchor="w",
    padx=20,
    pady=(18, 3)
)


tk.Label(
    input_box,
    text="Введите доменное имя, например google.com",
    font=("Arial", 10),
    fg=GRAY,
    bg=WHITE
).pack(
    anchor="w",
    padx=20,
    pady=(0, 12)
)


input_line = tk.Frame(
    input_box,
    bg=WHITE
)

input_line.pack(
    fill="x",
    padx=20,
    pady=(0, 20)
)


entry = tk.Entry(
    input_line,
    font=("Arial", 14),
    fg=TEXT,
    bg="#f8fafc",
    relief="solid",
    bd=1
)

entry.pack(
    side="left",
    fill="x",
    expand=True,
    ipady=9
)


check_button = tk.Label(
    input_line,
    text="Проверить",
    font=("Arial", 11, "bold"),
    fg="white",
    bg="#2563eb",
    cursor="hand2",
    padx=22,
    pady=9
)

check_button.pack(
    side="left",
    padx=(12, 0)
)

check_button.bind(
    "<Button-1>",
    lambda event: check_domain()
)

check_button.bind(
    "<Enter>",
    lambda event: check_button.config(bg="#1d4ed8")
)

check_button.bind(
    "<Leave>",
    lambda event: check_button.config(bg="#2563eb")
)


# ============================================================
# БЛОК РЕЗУЛЬТАТА
# ============================================================

result_box = tk.Frame(
    main,
    bg=WHITE,
    highlightbackground=LIGHT_GRAY,
    highlightthickness=1
)

result_box.pack(
    fill="both",
    expand=True
)


tk.Label(
    result_box,
    text="Результат",
    font=("Arial", 16, "bold"),
    fg=TEXT,
    bg=WHITE
).pack(
    anchor="w",
    padx=20,
    pady=(18, 10)
)


result = scrolledtext.ScrolledText(
    result_box,
    font=("Menlo", 11),
    fg=TEXT,
    bg="#f8fafc",
    relief="solid",
    bd=1,
    wrap=tk.WORD
)

result.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=(0, 15)
)


# ============================================================
# НИЖНЯЯ ПАНЕЛЬ
# ============================================================

bottom = tk.Frame(
    result_box,
    bg=WHITE
)

bottom.pack(
    fill="x",
    padx=20,
    pady=(0, 15)
)


status = tk.Label(
    bottom,
    text="● Готов к проверке",
    font=("Arial", 10),
    fg=GRAY,
    bg=WHITE
)

status.pack(
    side="left"
)


clear_button = tk.Button(
    bottom,
    text="Очистить",
    font=("Arial", 10),
    fg=TEXT,
    bg="#e2e8f0",
    activebackground="#cbd5e1",
    relief="flat",
    bd=0,
    command=clear
)

clear_button.pack(
    side="right",
    ipadx=15,
    ipady=5
)


# ============================================================
# ENTER
# ============================================================

entry.bind(
    "<Return>",
    lambda event: check_domain()
)


# ============================================================
# Начальный текст
# ============================================================

show_result(
    "Здесь появится информация о домене.\n\n"
    "Введите доменное имя выше\n"
    "и нажмите кнопку «Проверить»."
)

entry.focus()


# ============================================================
# Запуск
# ============================================================

root.mainloop()