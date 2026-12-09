class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return

        self.tail.next = new_node
        self.tail = new_node
        
def array_to_linked_list(numbers):
    linked_list = SinglyLinkedList()

    for number in numbers:
        linked_list.insert(number)
    return linked_list

def linked_list_to_array(linked_list):
    result = []
    current = linked_list.head
    while current is not None:
        result.append(current.data)
        current = current.next
    return result


numbers = [10, 20, 30, 40]
ll = array_to_linked_list(numbers)

numbers = linked_list_to_array(ll)
print(numbers)
