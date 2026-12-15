def parse_domain_info(data):
    result = {
        "domain": data.get("ldhName"),
        "registrar": None,
        "created": None,
        "expires": None,
        "status": [],
        "nameservers": [],
        "owner": None
    }

    # Даты
    for event in data.get("events", []):
        action = event.get("eventAction")
        date = event.get("eventDate")

        if action == "registration":
            result["created"] = date

        elif action == "expiration":
            result["expires"] = date

    # Статусы
    result["status"] = data.get("status", [])

    # DNS-серверы
    for nameserver in data.get("nameservers", []):
        name = nameserver.get("ldhName")

        if name:
            result["nameservers"].append(name)

    # Регистратор и владелец
    for entity in data.get("entities", []):
        roles = entity.get("roles", [])
        vcard = entity.get("vcardArray")

        if not vcard or len(vcard) < 2:
            continue

        properties = vcard[1]
        entity_info = {}

        for prop in properties:
            if len(prop) >= 4:
                entity_info[prop[0]] = prop[3]

        if "registrar" in roles:
            result["registrar"] = (
                entity_info.get("fn")
                or entity_info.get("org")
            )

        if "registrant" in roles:
            result["owner"] = (
                entity_info.get("fn")
                or entity_info.get("org")
            )

    return result