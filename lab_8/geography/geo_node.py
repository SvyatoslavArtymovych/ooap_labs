class GeoNode:
    def __init__(self, name: str):
        self.name = name
        self.children = []

    def add_child(self, node: "GeoNode"):
        self.children.append(node)
