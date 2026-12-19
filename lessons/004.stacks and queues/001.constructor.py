class Node:
    def __init__(self, value=0):
        self.value = value
        self.next = None


class Stack:
    def __init__(self, val):
        node = Node(val)
        self.top = node
        # remember no tail here
        self.height = 1 # instead of length here we track height 

    def print_stack(self):
        current = self.top
        while current:
            print(current.value)
            current = current.next


custom_stack = Stack(10)

custom_stack.print_stack()
