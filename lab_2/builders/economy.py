from .base import SweetSetBuilder


class EconomyBuilder(SweetSetBuilder):

    def add_lollipops(self):
        self.set.lollipops = 0.4

    def add_chocolate(self):
        self.set.chocolate = 0.2

    def add_waffles(self):
        self.set.waffles = 0.3

    def add_dragee(self):
        self.set.dragee = 0.1
