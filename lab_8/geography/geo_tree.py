from geography.breadth_iterator import BreadthIterator


class GeoTree:
    def __init__(self, root):
        self.root = root

    def create_iterator(self):
        return BreadthIterator(self.root)
