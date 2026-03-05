from __future__ import annotations
from typing import Optional, List
from components.base_component import MapComponent


class MapComposite(MapComponent):
    def __init__(self, name: str, x: int = 0, y: int = 0):
        super().__init__(name, x, y)
        self._children: List[MapComponent] = []

    def add_component(self, component: MapComponent) -> None:
        component.set_parent(self)
        self._children.append(component)

    def draw(self, x: int, y: int) -> None:
        ax, ay = self.abs_pos(x, y)
        print(f"[GROUP] {self.name} at ({ax}, {ay})")

        for ch in self._children:
            ch.draw(ax, ay)

    def find_child(self, name: str) -> Optional[MapComponent]:
        if self.name == name:
            return self

        for ch in self._children:
            found = ch.find_child(name)
            if found is not None:
                return found

        return None
