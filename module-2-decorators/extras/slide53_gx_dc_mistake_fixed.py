# Module 2, slide 53: A list default in a dataclass (fixed)
from dataclasses import dataclass, field


@dataclass
class Cart:
    owner: str
    items: list = field(default_factory=list)


ana = Cart("Ana")
ana.items.append("Egg")
print(ana, Cart("Ben"))
