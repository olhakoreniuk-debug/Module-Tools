from dataclasses import dataclass
from enum import Enum
import datetime


class OperatingSystem(Enum):
    UBUNTU = "Ubuntu"
    ARCH_LINUX = "Arch Linux"
    WINDOWS = "Windows"
    MACOS = "macOS"


@dataclass
class Person:
    name: str
    date_of_birth: datetime.date
    preferred_operating_system: OperatingSystem

    def is_adult(self) -> bool:
        today = datetime.date.today()
        age = today.year - self.date_of_birth.year

        if (today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day):
            age -= 1

        return age >= 18


imran = Person("Imran", datetime.date(2003, 4, 10), OperatingSystem.UBUNTU)
eliza = Person("Eliza", datetime.date(1991, 8, 20), OperatingSystem.ARCH_LINUX)

print(imran.name)
print(imran.preferred_operating_system.value)

print(eliza.name)
print(eliza.preferred_operating_system.value)