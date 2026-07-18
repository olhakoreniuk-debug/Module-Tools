def get_name(person: dict[str, str]) -> str:
    return person["name"]


def get_preferred_operating_system(person: dict[str, str]) -> str:
    return person["preferred_operating_system"]


imran = {
    "name": "Imran",
    "preferred_operating_system": "Ubuntu",
}

print(get_name(imran))
print(get_preferred_operating_system(imran))