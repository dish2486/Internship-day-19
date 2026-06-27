def search_by_name(users, keyword):

    results = []

    for user in users:
        if keyword.lower() in user["name"].lower():
            results.append(user)

    return results


def search_by_city(users, keyword):

    results = []

    for user in users:
        if keyword.lower() in user["address"]["city"].lower():
            results.append(user)

    return results


def search_by_company(users, keyword):

    results = []

    for user in users:
        if keyword.lower() in user["company"]["name"].lower():
            results.append(user)

    return results