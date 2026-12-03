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

    # this is without accounting for edge cases (ie. see edge cases in the single linked list)
    def append(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            node.prev = (
                self.tail
            )  # the diff that you need to point the prev pointer of the node to the tail
            self.tail = node

        self.length += 1
        return True

    def pop(self):
        if self.length == 0:
            return None

        temp = self.tail

        if self.length == 1:
            self.head = None
            self.tail = None
        else:
            self.tail = temp.prev
            self.tail.next = None
            temp.prev = None

        self.length -= 1
        return temp

    def prepend(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        self.length += 1
        return True

    def popfirst(self):
        if self.length == 0:
            return None

        temp = self.head
        if self.length == 1:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None
            temp.next = None
        self.length -= 1
        return temp

    def get(self, index):
        if index < 0 or index >= self.length:
            return None
        temp = self.head
        if index < self.length / 2:  # if the index is in the first half of the list
            for _ in range(index):
                temp = temp.next
        else:
            temp = self.tail
            for _ in range(self.length - 1, index, -1):
                temp = temp.prev
        return temp

    def set_value(self, index, val):
        node_to_change = self.get(index)
        if node_to_change is None:
            return False
        node_to_change.value = val
        return True

    def insert(self, index, val):
        if index < 0 or index > self.length:
            return None

        if index == 0:
            return self.prepend(val)
        elif index == self.length:
            return self.append(val)

        new_node = Node(val)
        node_before = self.get(index - 1)
        node_after = node_before.next
        node_before.next = new_node
        new_node.prev = node_before
        node_after.prev = new_node
        new_node.next = node_after
        self.length += 1
        return True

    def remove(self, index):
        if index < 0 or index >= self.length:
            return None

        if index == 0:
            return self.popfirst()

        if index == self.length - 1:
            return self.pop()

        node_to_remove = self.get(index)

        before = node_to_remove.prev
        after = node_to_remove.next

        before.next = after
        after.prev = before

        node_to_remove.next = None
        node_to_remove.before = None
        self.length -= 1
        return node_to_remove


doublely_linked_list = DoubleLinkedList(1)

doublely_linked_list.append(2)
doublely_linked_list.append(3)
doublely_linked_list.append(4)
doublely_linked_list.append(5)

doublely_linked_list.insert(3, 50)

doublely_linked_list.remove(3)

doublely_linked_list.print()
