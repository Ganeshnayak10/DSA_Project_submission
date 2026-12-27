class HashTable:
    """Hash table with separate chaining; collisions share a bucket list."""
    def __init__(self, capacity=101):
        self.capacity = max(1, capacity)
        self.buckets = [[] for _ in range(self.capacity)]
        self.size = 0

    def _index(self, key):
        # Polynomial rolling hash; deterministic and suitable for this teaching project.
        value = 0
        for char in str(key):
            value = (value * 31 + ord(char)) % self.capacity
        return value

    def set(self, key, value):
        bucket = self.buckets[self._index(key)]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])
        self.size += 1

    def get(self, key, default=None):
        for stored_key, value in self.buckets[self._index(key)]:
            if stored_key == key:
                return value
        return default

    def delete(self, key):
        bucket = self.buckets[self._index(key)]
        for i, pair in enumerate(bucket):
            if pair[0] == key:
                del bucket[i]
                self.size -= 1
                return True
        return False

    def contains(self, key):
        marker = object()
        return self.get(key, marker) is not marker
