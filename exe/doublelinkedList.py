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

    def print_list_reverse(self):
        current = self.tail
        while current:
            print(current.value)
            current = current.prev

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

    def isPandlorium(self):
        # we treat empty as a pandlorium
        if self.head is None:
            return True
        start = self.head
        end = self.tail
        for _ in range(self.length // 2):  # // divide and round down
            if start.value != end.value:
                return False
            start = start.next
            end = end.prev

        return True

    def revese(self):
        current = self.head
        while current:
            temp = current.prev  # making the second pointer
            # revirsing between the current node pointers
            current.prev = current.next
            current.next = temp

            # moving the 2 pointers ahead
            temp = current
            current = current.prev

        temp = self.head
        self.head = self.tail
        self.tail = temp
        self.print()

    def partition_list(self, x):
        smaller_than = Node(0)
        bigger_than = Node(0)
        pontier1 = smaller_than
        pontier2 = bigger_than

        current = self.head

        while current:
            if current.value < x:
                pontier1.next = current
                current.prev = pontier1
                pontier1 = current
            else:
                pontier2.next = current
                current.prev = pontier2
                pontier2 = current
            current = current.next

        pontier2.next = None  # VIP as it may point to the mother list nodes yet
        pontier1.next = bigger_than.next
        if bigger_than.next:
            bigger_than.next.prev = pontier1
        self.head = smaller_than.next
        self.head.prev = None
        smaller_than.next = None

    def reverse_between(self, start_index, end_index):
        if self.head is None:
            return
        dummy = Node(0)
        dummy.next = self.head
        self.head.prev = dummy
        prev = dummy
        for _ in range(start_index):
            prev = prev.next

        current = prev.next

        for _ in range(end_index - start_index):
            to_move = current.next
            current.next = to_move.next
            if to_move.next:
                to_move.next.prev = current

            to_move.next = prev.next
            prev.next.prev = to_move
            prev.next = to_move
            to_move.prev = prev

        if end_index == self.length - 1:
            self.tail = current
        self.head = dummy.next
        self.head.prev = None

    def swap_pairs(self):
        dummy = Node(0)
        dummy.next = self.head
        self.head.prev = dummy

        prev = dummy
        first = self.head

        while first and first.next:
            second = first.next
            prev.next = second
            first.prev = second
            first.next = second.next
            second.next = first
            second.prev = prev

            if first.next:
                first.next.prev = first

            prev = first
            first = first.next

        self.head = dummy.next
        self.head.before = None
        dummy.next = None


# 1 <-> 2 <-> 3 <-> 4 <-> 5,  reverse indexes 2 to 4
my_dll = DoubleLinkedList(1)
for value in [2, 3, 4, 5]:
    my_dll.append(value)

my_dll.swap_pairs()

my_dll.print()