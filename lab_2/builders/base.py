from abc import ABC, abstractmethod

from models import SweetSet


class SweetSetBuilder(ABC):

    def __init__(self):
        self.set = SweetSet()

    def create_set(self, name):
        self.set = SweetSet()
        self.set.name = name

    @abstractmethod
    def add_lollipops(self):
        pass

    @abstractmethod
    def add_chocolate(self):
        pass

    @abstractmethod
    def add_waffles(self):
        pass

    @abstractmethod
    def add_dragee(self):
        pass

    def get_result(self):
        return self.set
