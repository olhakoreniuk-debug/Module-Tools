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


@dataclass
class Volunteer(Person):
    github_username: str


@dataclass
class Trainee(Person):
    cohort: str


volunteer = Volunteer(
    "Imran",
    datetime.date(2003, 4, 10),
    OperatingSystem.UBUNTU,
    "imran-dev",
)

trainee = Trainee(
    "Eliza",
    datetime.date(1991, 8, 20),
    OperatingSystem.ARCH_LINUX,
    "class-oct2025-2",
)

print(volunteer.name)
print(volunteer.github_username)
print(volunteer.is_adult())

print(trainee.name)
print(trainee.cohort)
print(trainee.is_adult())