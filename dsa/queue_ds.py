class Queue:
    """FIFO queue for processing pending claim requests."""
    def __init__(self): self._items = []
    def enqueue(self, item): self._items.append(item)
    def dequeue(self):
        if self.is_empty(): raise IndexError("dequeue from empty queue")
        return self._items.pop(0)
    def is_empty(self): return len(self._items) == 0
    def __len__(self): return len(self._items)
