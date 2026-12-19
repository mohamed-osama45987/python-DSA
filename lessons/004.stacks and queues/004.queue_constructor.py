class Node:
    def __init__(self, value=0):
        self.value = value
        self.next = None


class Queue:
    def __init__(self, val):
        node = Node(val)
        self.first = node
        self.last = node
        self.length = 1

    def print_queue(self):
        current = self.first
        if current is None:
            print("Empty queue")
        while current:
            print(current.value)
            current = current.next

    def enqueue(self,val):
        node_to_add = Node(val)
        if self.first is None:
            self.first, self.last = node_to_add
        else:
            self.last.next = node_to_add
            self.last = node_to_add
        self.length += 1



custom_queue = Queue(10)

custom_queue.print_queue()
