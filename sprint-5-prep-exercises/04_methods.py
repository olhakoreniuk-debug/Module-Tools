import datetime


class Person:
    def __init__(self, name: str, date_of_birth: datetime.date, preferred_operating_system: str):
        self.name = name
        self.date_of_birth = date_of_birth
        self.preferred_operating_system = preferred_operating_system

    def is_adult(self) -> bool:
        today = datetime.date.today()
        age = today.year - self.date_of_birth.year

        if (today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day):
            age -= 1

        return age >= 18


imran = Person("Imran", datetime.date(2003, 4, 10), "Ubuntu")
eliza = Person("Eliza", datetime.date(1991, 8, 20), "Arch Linux")

print(imran.name)
print(imran.is_adult())

print(eliza.name)
print(eliza.is_adult())
# Methods keep behaviour close to the data it uses.
# Calling imran.is_adult() is clearer than calling is_adult(imran),
# because the age-checking logic belongs to the Person object.