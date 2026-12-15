import whois


def get_whois_info(domain):
    """
    Получает информацию о домене через WHOIS.
    Используется для доменов .ru.
    """

    try:
        data = whois.whois(domain)

        # Домен не найден
        if not data.domain_name:
            raise ValueError(
                f"Домен '{domain}' не зарегистрирован или не найден."
            )

        return {
            "domain": data.domain_name,
            "registrar": data.registrar,
            "created": data.creation_date,
            "expires": data.expiration_date,
            "status": data.status,
            "nameservers": data.name_servers,
            "owner": data.name or data.org
        }

    except Exception as error:
        error_text = str(error)

        if "No entries found" in error_text:
            raise ValueError(
                f"Домен '{domain}' не зарегистрирован или не найден."
            )

        raise