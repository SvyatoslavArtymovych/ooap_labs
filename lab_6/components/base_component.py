from __future__ import annotations
from abc import ABC, abstractmethod
from typing import Optional


class MapComponent(ABC):
    def __init__(self, name: str, x: int = 0, y: int = 0):
        self.parent: Optional["MapComponent"] = None
        self.name: str = name
        self._x: int = int(x)
        self._y: int = int(y)

    def set_parent(self, parent: Optional["MapComponent"]) -> None:
        self.parent = parent

    def abs_pos(self, parent_x: int, parent_y: int) -> tuple[int, int]:
        return parent_x + self._x, parent_y + self._y

    @abstractmethod
    def draw(self, x: int, y: int) -> None:
        raise NotImplementedError

    def find_child(self, name: str) -> Optional["MapComponent"]:
        return self if self.name == name else None
