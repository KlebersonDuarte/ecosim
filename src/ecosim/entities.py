from dataclasses import dataclass


@dataclass
class Animal:
    x: int
    y: int
    energy: int = 8
    age: int = 0


@dataclass
class Plant:
    x: int
    y: int
