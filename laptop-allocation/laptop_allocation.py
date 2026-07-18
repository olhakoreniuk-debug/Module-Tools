from itertools import permutations
from dataclasses import dataclass
from enum import Enum
from typing import Dict, List, Tuple


class OperatingSystem(Enum):
    MACOS = "macOS"
    ARCH = "Arch Linux"
    UBUNTU = "Ubuntu"


@dataclass(frozen=True)
class Person:
    name: str
    age: int
    preferred_operating_system: Tuple[OperatingSystem, ...]


@dataclass(frozen=True)
class Laptop:
    id: int
    manufacturer: str
    model: str
    screen_size_in_inches: float
    operating_system: OperatingSystem


def get_sadness(person: Person, laptop: Laptop) -> int:
    try:
        return person.preferred_operating_system.index(laptop.operating_system)
    except ValueError:
        return 100
def calculate_total_sadness(people: List[Person], laptops: Tuple[Laptop, ...]) -> int:
    total = 0

    for person, laptop in zip(people, laptops):
        total += get_sadness(person, laptop)

    return total


def allocate_laptops(people: List[Person], laptops: List[Laptop]) -> Dict[Person, Laptop]:
    best_laptop_order = min(
        permutations(laptops, len(people)),
        key=lambda laptop_order: calculate_total_sadness(people, laptop_order),
    )

    allocation: Dict[Person, Laptop] = {}

    for person, laptop in zip(people, best_laptop_order):
        allocation[person] = laptop

    return allocation

people = [
    Person("Olha", 30, (OperatingSystem.UBUNTU, OperatingSystem.ARCH, OperatingSystem.MACOS)),
Person("Sima", 25, (OperatingSystem.MACOS, OperatingSystem.UBUNTU)),
]

laptops = [
    Laptop(1, "Dell", "XPS 13", 13.3, OperatingSystem.UBUNTU),
    Laptop(2, "Apple", "MacBook Air", 13.6, OperatingSystem.MACOS),
]

allocation = allocate_laptops(people, laptops)

for person, laptop in allocation.items():
    print(f"{person.name} gets {laptop.manufacturer} {laptop.model} with {laptop.operating_system.value}")