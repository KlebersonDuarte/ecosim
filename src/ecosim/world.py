"""Regras do mundo; não depende de Pygame para ser testável."""

import random

from ecosim.entities import Animal


class World:
    def __init__(self, width: int = 32, height: int = 22, seed: int = 7):
        if width < 5 or height < 5:
            raise ValueError("O mundo precisa ter pelo menos 5 x 5 células.")
        self.width, self.height = width, height
        self.seed = seed
        self.rng = random.Random(seed)
        self.tick_count = 0
        self.plants: set[tuple[int, int]] = set()
        self.animals: list[Animal] = []
        self._populate()

    def _empty_cell(self) -> tuple[int, int]:
        for _ in range(1000):
            cell = (self.rng.randrange(self.width), self.rng.randrange(self.height))
            if cell not in self.plants and not any((a.x, a.y) == cell for a in self.animals):
                return cell
        return (self.rng.randrange(self.width), self.rng.randrange(self.height))

    def _populate(self) -> None:
        for _ in range(int(self.width * self.height * 0.12)):
            self.plants.add((self.rng.randrange(self.width), self.rng.randrange(self.height)))
        for _ in range(max(3, self.width * self.height // 180)):
            x, y = self._empty_cell()
            self.animals.append(Animal(x, y, energy=self.rng.randint(6, 12)))

    def reset(self, seed: int | None = None) -> None:
        self.__init__(self.width, self.height, self.seed if seed is None else seed)

    def tick(self) -> None:
        """Avança uma geração: cada animal move, pode comer e gasta energia."""
        self.tick_count += 1
        survivors: list[Animal] = []
        newborns: list[Animal] = []
        occupied: set[tuple[int, int]] = set()
        # Mantém as posições dos animais que ainda não foram processados; assim um animal
        # não pode se mover para uma célula ocupada por outro que ainda vai agir neste ciclo.
        remaining_positions = {(a.x, a.y) for a in self.animals}
        for animal in self.animals:
            remaining_positions.discard((animal.x, animal.y))
            animal.age += 1
            animal.energy -= 1
            moves = [
                (animal.x, animal.y),
                (animal.x + 1, animal.y),
                (animal.x - 1, animal.y),
                (animal.x, animal.y + 1),
                (animal.x, animal.y - 1),
            ]
            self.rng.shuffle(moves)
            for x, y in moves:
                cell = (x, y)
                if (
                    0 <= x < self.width
                    and 0 <= y < self.height
                    and cell not in occupied
                    and cell not in remaining_positions
                ):
                    animal.x, animal.y = cell
                    break
            cell = (animal.x, animal.y)
            if cell in self.plants:
                self.plants.remove(cell)
                animal.energy += 5
            if (
                animal.energy > 14
                and len(self.animals) + len(newborns) < 300
                and self.rng.random() < 0.18
            ):
                animal.energy -= 6
                newborns.append(Animal(animal.x, animal.y, energy=6))
            if animal.energy > 0 and animal.age < 500:
                survivors.append(animal)
                occupied.add((animal.x, animal.y))
        self.animals = survivors + newborns
        animal_cells = {(a.x, a.y) for a in self.animals}
        # Plantas crescem com probabilidade baixa em uma célula vazia.
        for _ in range(max(1, self.width * self.height // 12)):
            cell = (self.rng.randrange(self.width), self.rng.randrange(self.height))
            if cell not in animal_cells:
                self.plants.add(cell)
        # Evita crescimento ilimitado durante simulações muito longas.
        if len(self.plants) > self.width * self.height * 0.65:
            self.plants = set(
                self.rng.sample(list(self.plants), int(self.width * self.height * 0.65))
            )

    def stats(self) -> dict[str, int]:
        return {"tick": self.tick_count, "animals": len(self.animals), "plants": len(self.plants)}
