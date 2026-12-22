# Module 2, slide 53: A list default in a dataclass (wrong on purpose)
from dataclasses import dataclass


@dataclass
class Cart:
    owner: str
    items: list = []


ana = Cart("Ana")
