class Node:
    def __init__(self, value=0):
        self.value = value
        self.next = None
        self.prev = None


class DoubleLinkedList:
    def __init__(self, value):
        node = Node(value)
        self.head = node
        self.tail = node
        self.length = 1

    def print(self):
        current = self.head
        while current:
            print(current.value)
            current = current.next

doublely_linked_list = DoubleLinkedList(1)


doublely_linked_list.print()
