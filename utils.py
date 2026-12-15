import re


def clean_domain(domain):
    """
    Очищает введённый адрес от протокола,
    www, пути и других частей URL.
    """

    domain = domain.strip().lower()

    # Убираем http:// и https://
    domain = re.sub(r"^https?://", "", domain)

    # Убираем www.
    domain = re.sub(r"^www\.", "", domain)

    # Убираем путь
    domain = domain.split("/")[0]

    # Убираем параметры
    domain = domain.split("?")[0]

    # Убираем якорь
    domain = domain.split("#")[0]

    # Убираем точку в конце
    domain = domain.rstrip(".")

    return domain


def validate_domain(domain):
    """
    Проверяет корректность имени домена.
    """

    pattern = (
        r"^(?=.{1,253}$)"
        r"(?:[a-zA-Z0-9]"
        r"(?:[a-zA-Z0-9-]{0,61}"
        r"[a-zA-Z0-9])?\.)+"
        r"[a-zA-Z]{2,63}$"
    )

    return re.match(pattern, domain) is not None


def print_domain_info(info):
    """
    Выводит информацию о домене в удобном формате.
    """

    print("\n" + "=" * 60)
    print("ИНФОРМАЦИЯ О ДОМЕНЕ")
    print("=" * 60)

    print(f"Домен             : {info.get('domain') or 'не указан'}")
    print(f"Регистратор       : {info.get('registrar') or 'не указан'}")
    print(f"Дата регистрации  : {info.get('created') or 'не указана'}")
    print(f"Дата окончания    : {info.get('expires') or 'не указана'}")

    print("\nСтатус домена:")
    
    statuses = info.get("status")

    if statuses:
        if isinstance(statuses, str):
            statuses = [statuses]

        for status in statuses:
            print(f"  • {status}")
    else:
        print("  • не указан")

    print("\nDNS-серверы:")

    nameservers = info.get("nameservers")

    if nameservers:
        if isinstance(nameservers, str):
            nameservers = [nameservers]

        for server in nameservers:
            print(f"  • {server}")
    else:
        print("  • не указаны")

    print("\nИнформация о владельце:")

    owner = info.get("owner")

    if owner:
        print(f"  {owner}")
    else:
        print("  информация скрыта или не опубликована")

    print("=" * 60)