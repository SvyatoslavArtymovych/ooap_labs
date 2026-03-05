from components.base_component import MapComponent


class MapLeaf(MapComponent):
    def __init__(self, name: str, kind: str, x: int = 0, y: int = 0):
        super().__init__(name, x, y)
        self.kind = kind

    def draw(self, x: int, y: int) -> None:
        ax, ay = self.abs_pos(x, y)
        print(f"  - {self.kind}: {self.name} at ({ax}, {ay})")
