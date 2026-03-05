from collections import deque


class BreadthIterator:
    def __init__(self, root):
        self.queue = deque()
        if root:
            self.queue.append(root)

    def first(self):
        if not self.queue:
            return None
        return self.queue[0]

    def next(self):
        if not self.queue:
            return None

        current = self.queue.popleft()

        for child in current.children:
            self.queue.append(child)

        return current

    def is_done(self):
        return len(self.queue) == 0
