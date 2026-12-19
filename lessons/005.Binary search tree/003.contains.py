class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        new_node = Node(value)
        # empty tree senario
        if self.root is None:
            self.root = new_node
            return True
        temp = self.root
        while True:
            if temp.value == new_node.value: # second edge case if the value we are tring to add is equal
                    return False
            if new_node.value < temp.value: # we need to go left if the value i am adding is less than the value of temp node 
                if temp.left is None: # if there is nothing on the left assing the new node
                    temp.left = new_node
                    return True
                temp = temp.left # change temp the left node and loop again
            else: # we go right
                if temp.right is None:
                    temp.right = new_node
                    return True
                temp = temp.right

    def contains(self, value):
        if self.root is None:
            return False
        temp = self.root
        while temp:
            if value > temp.value:
                temp = temp.right
            elif value < temp.value:
                temp = temp.left
            else: # equal to 
                return True
        return False