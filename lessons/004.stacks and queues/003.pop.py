class Node:
    def __init__(self, value=0):
        self.value = value
        self.next = None


class Stack:
    def __init__(self, val):
        node = Node(val)
        self.top = node
        # remember no tail here
        self.height = 1  # instead of length here we track height

    def print_stack(self):
        current = self.top
        if current is None:
            print("Empty stack")
        while current:
            print(current.value)
            current = current.next

    def push(self, value):
        new_node = Node(value)
        if self.top is Node:
            self.top = new_node
        else:
            new_node.next = self.top
            self.top = new_node
        self.height += 1

    def pop(self):
        if self.top is None:
            return None
        temp = self.top
        self.top = temp.next
        temp.next = None
        self.height -= 1
        return temp


custom_stack = Stack(1)

for i in [2, 3, 4, 5]:
    custom_stack.push(i)


custom_stack.pop()

custom_stack.print_stack()
