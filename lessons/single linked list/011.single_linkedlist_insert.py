# we are focusing on insert method
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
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
        last_node = self.tail
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            last_node.next = new_node
            self.tail = new_node
        self.length += 1
        return True

    def pop(self):
        empty_linked_list = (
            self.head == None
        )  # the first edge case where list is already empty
        one_node_list = (
            self.length == 1 and self.head == self.tail
        )  # second  case where list contain 1 item
        if empty_linked_list:
            return None
        elif one_node_list:
            node_to_return = self.head
            # just point both head and tail to none
            self.head = None
            self.tail = None
            self.length -= 1
            return node_to_return
        else:
            # we will have 2 poitners pointing to the head the begining
            prev_node = self.head
            current_node = self.head
            while (
                current_node is not self.tail
            ):  # here we need 2 pointers 1 for the node before the last node and one for the last node
                prev_node = current_node
                current_node = current_node.next
            self.tail = prev_node  # pointing the tail to the node before the last node
            prev_node.next = (
                None  # pointing the pointer of the node before the last node to None
            )
            self.length -= 1  # decrymenting the length
            return current_node.value  # returning the node we have poped

    def prepend(self, value):
        new_node = Node(value)
        empty_list = (
            self.length == 0
        )  # 1 edge case where list is empty then head an tail should point to new node
        if empty_list:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = (
                self.head
            )  # getting the value of the current header and assign it as the pointer value of the new node
            self.head = new_node  # moving the header pointer to point to new node
        self.length += 1
        return True

    def pop_first(self):
        # edge case if list is empty
        empty_list = self.length == 0
        if empty_list:
            return None
        else:
            node_to_remove = self.head  # first we make a temp var
            self.head = node_to_remove.next  # point the head to the next node
            node_to_remove.next = (
                None  # the node we removed pointer now need to point to None
            )
            self.length -= 1
            # after removing the node it there is no nodes left just point the tail to None as
            # now the head point to none
            if self.length == 0:
                self.tail = None
            return node_to_remove.value

    def get(self, index):
        if (
            index >= self.length or index < 0
        ):  # 1 edge case where index is out of range (-1 or greater than the length of the list)
            return None
        else:
            node_to_return = self.head  # we assign a node to the had
            for _ in range(index):  # loop until we reach index
                node_to_return = node_to_return.next
            return node_to_return

    def set_value(self, index, value):
        node_to_change = self.get(index)  # will give us the node we want
        if node_to_change is not None:  # if it returned a node not None
            node_to_change.value = value  # change the value of the node
            return True
        else:
            return False

    def insert(self, index, value):
        if index < 0 or index > self.length: #  1 edge case where index is out of range (-1 or greater than the length of the list)
            return False
        if index == 0:  # if want to add at the begining of list
            return self.prepend(value)
        if index == self.length:  # if you want to add to the end of list
            return self.append(value)
        node_to_insert = Node(value)  # creating a node to be inserted
        node_at_index = self.get(index - 1) # we want to get the node before the index we want to insert
        node_to_insert.next = node_at_index.next
        node_at_index.next = node_to_insert
        self.length += 1 # do not forget to increment the list
        return True





my_linked_list = LinkedList(4)

my_linked_list.append(5)
my_linked_list.append(6)

my_linked_list.print_list()  # 4 , 5 and 6 will be returned

print("After Popping item")
my_linked_list.pop()
my_linked_list.print_list()  # will give you 4 , 5

my_linked_list.prepend(10)
my_linked_list.prepend(11)
print("After appending")
my_linked_list.print_list()  # 11 10 4 5

my_linked_list.pop_first()
print("After poping first")
my_linked_list.print_list()  # 10 4 5
print("After get")
print(my_linked_list.get(2).value)  # 5

print("Afret set value")
my_linked_list.set_value(2, 3)  # 10 4 3
my_linked_list.print_list()

print("After insert")
my_linked_list.insert(0, 8)  # 8 10 4 3
my_linked_list.insert(1, 8)  # 8 8 10 4 3
my_linked_list.insert(3, 8)  # 8 8 10 8 4 3
my_linked_list.print_list()  # 8 8 10 8 4 3
