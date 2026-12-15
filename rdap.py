import requests


RDAP_SERVERS = {
    "com": "https://rdap.verisign.com/com/v1/domain/",
    "net": "https://rdap.verisign.com/net/v1/domain/",
    "org": "https://rdap.publicinterestregistry.org/rdap/domain/",
}


def get_rdap_info(domain):
    """
    Получает информацию о домене через RDAP.
    """

    tld = domain.split(".")[-1].lower()

    if tld not in RDAP_SERVERS:
        raise ValueError(
            f"Доменная зона '.{tld}' пока не поддерживается."
        )

    url = RDAP_SERVERS[tld] + domain

    headers = {
        "User-Agent": "DomainInfo/1.0"
    }

    response = requests.get(
        url,
        headers=headers,
        timeout=10
    )

    if response.status_code == 404:
        raise ValueError(
            f"Домен '{domain}' не найден."
        )

    if response.status_code == 403:
        raise ValueError(
            "Сервер запретил выполнение запроса."
        )

    response.raise_for_status()

    return response.json()