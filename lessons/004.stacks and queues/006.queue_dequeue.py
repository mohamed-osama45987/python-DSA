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

    # we always add to the end and remove from the start
    def enqueue(self, val):
        node_to_add = Node(val)
        if self.first is None:  # edge case if the queue is already empty
            self.first, self.last = node_to_add, node_to_add
        else:
            self.last.next = node_to_add
            self.last = node_to_add
        self.length += 1

    def dequeue(self):
        # empty list
        if self.first is None:
            return None
        # one node list
        temp = self.first
        if self.length == 1:
            self.first, self.last = None, None
        else:
            self.first = temp.next
            temp.next = None
        self.length -= 1
        return temp


custom_queue = Queue(1)
custom_queue.enqueue(2)
custom_queue.enqueue(3)
custom_queue.enqueue(4)
custom_queue.enqueue(5)
custom_queue.print_queue()

print("After dequeue ----")
custom_queue.dequeue()
custom_queue.dequeue()

custom_queue.print_queue()
