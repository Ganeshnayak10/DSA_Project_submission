class Node:
    def __init__(self, data):
        self.data, self.next = data, None

class LinkedList:
    """Singly linked list used to organize active item records."""
    def __init__(self):
        self.head = None
        self.size = 0

    def append(self, data):
        node = Node(data)
        if self.head is None:
            self.head = node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = node
        self.size += 1

    def to_list(self):
        result, current = [], self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def find_by_id(self, item_id):
        current = self.head
        while current:
            if current.data.get("id") == item_id:
                return current.data
            current = current.next
        return None
