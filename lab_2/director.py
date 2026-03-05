from builders import SweetSetBuilder


class Director:

    def __init__(self, builder: SweetSetBuilder):
        self.builder = builder

    def construct(self, name):
        self.builder.create_set(name)
        self.builder.add_lollipops()
        self.builder.add_chocolate()
        self.builder.add_waffles()
        self.builder.add_dragee()
        return self.builder.get_result()
