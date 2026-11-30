class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class Linked_list:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1

    def print_list(self):
        current_node = self.head
        while current_node is not None:
            print(current_node.value)
            current_node = current_node.next

    def append(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            last_node = self.tail
            last_node.next = new_node
            self.tail = new_node
        self.length += 1
        return True

    def pop(self):
        if self.length == 0:
            return None
        elif self.length == 1:
            self.head = None
            self.tail = None
        else:
            current_node = self.head
            while current_node.next is not self.tail:
                current_node = current_node.next
            self.tail = current_node
            current_node.next = None
        self.length -= 1

    def prepend(self, value):
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node = Node(value)
            new_node.next = self.head
            self.head = new_node
        self.length += 1
        return True

    def pop_first(self):
        if self.head is None:
            return None
        elif self.length == 1:
            self.head = None
            self.tail = None
        else:
            first_node = self.head
            self.head = first_node.next
            first_node.next = None

        self.length -= 1

    def get(self, index):
        if index > self.length or index < 0:
            return None
        else:
            node_to_return = self.head
            for _ in range(index):
                node_to_return = node_to_return.next
            return node_to_return

    def set_value(self, index, value):
        node_to_change = self.get(index)
        if node_to_change is None:
            return False
        else:
            node_to_change.value = value
            return True

    def insert(self, index, value):
        if index < 0 or index > self.length:
            return False
        elif index == 0:
            self.prepend(value)
        elif index == self.length:
            self.append(value)
        else:
            new_node = Node(value)
            pre_index_node = self.get(index - 1)
            new_node.next = pre_index_node.next
            pre_index_node.next = new_node
            self.length += 1
            return True

    def remove(self, index):
        if index >= self.length or index < 0:
            return None
        elif index == 0:
            self.pop_first()
        elif index == self.length:
            self.pop()
        else:
            pre_node_index = self.get(index - 1)
            current_node = self.get(index)
            pre_node_index.next = current_node.next
            current_node.next = None
            self.length -= 1
            return True

    def reverse(self):
        if self.head is None:
            return None
        elif self.length == 1:
            return self.head
        else:
            temp = self.head
            self.head = self.tail
            self.tail = temp

            before = None
            for _ in range(self.length):
                after = temp.next
                temp.next = before
                before = temp
                temp = after

    # floyd fast and slow pointers
    def find_middle_node(self):
        slow = self.head
        fast = self.head
        while fast is not None and fast.next is not None:
            fast = slow.next.next
            slow = slow.next
        return slow.value

    def contains_cycle(self):
        slow = self.head
        fast = self.head
        while fast is not None and fast.next is not None:
            fast = slow.next.next
            slow = slow.next
            if fast == slow:
                return True
        return False

    def find_k_element_from_end(self, k):
        slow = self.head
        fast = self.head

        for _ in range(k):
            if fast is None:
                return None
            else:
                fast = fast.next

        while fast:
            fast = fast.next
            slow = slow.next

        return slow

    def remove_k_element_from_end(self, k):
        dummy_node = Node(1)
        dummy_node.next = self.head
        fast = self.head
        slow = dummy_node

        for _ in range(k):
            if fast is None:
                return None
            else:
                fast = fast.next

        while fast:
            fast = fast.next
            slow = slow.next

        slow.next = slow.next.next

        return dummy_node.next

    def remove_dubs(self):
        seen_set = set()
        prev_node = None
        current_node = self.head
        while current_node:
            if current_node.value in seen_set:
                prev_node.next = current_node.next
                prev_node = current_node
            else:
                seen_set.add(current_node.value)
                prev_node = current_node
            current_node = current_node.next

    # used with lists that have 1 and 0 values only
    def get_decimal_value(self):
        total = 0
        current_node = self.head

        while current_node:
            total = (total * 2) + current_node.value
            current_node.next
        return total

    def partition(self, x):
        small = Node(0)
        big = Node(0)
        prev1 = small
        prev2 = big

        current = self.head

        while current:
            if current.value >= x:
                prev2.next = current
                prev2 = current
            else:
                prev1.next = current
                prev1 = current
            current = current.next

        prev1.next = big.next
        big.next = None

    def reverse_between(self, start_index, end_index):
        if not self.head or start_index == end_index:
            return self.head

        dummy_node = Node(0)
        dummy_node.next = self.head
        previous_node = dummy_node

        # the -1 here is to discart the index of the dummy node ie 1 starts from the first node you got in the list
        for _ in range(start_index - 1):
            previous_node = previous_node.next

        current_node = previous_node.next

        for _ in range(end_index - start_index):
            node_to_move = current_node.next
            current_node.next = node_to_move.next
            node_to_move.next = previous_node.next
            previous_node.next = node_to_move

        self.head = dummy_node.next

    def swap_pairs(self):
        dummy = Node(0) # making a node and pointing it ot the head of the list 
        dummy.next = self.head

        prev = dummy
        first = self.head
        while first is not None and first.next is not None:
            # reverse nodes
            second = first.next
            prev.next = second
            first.next = second.next
            second.next = first
            # to keep the loop going
            prev = first
            first = first.next 

        self.head = dummy.next
    

example_list = Linked_list(1)

example_list.append(2)
example_list.append(3)
example_list.append(4)
example_list.append(5)

# example_list.print_list()

example_list.swap_pairs()
example_list.print_list()


