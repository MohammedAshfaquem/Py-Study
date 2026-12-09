class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None
    def insert(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def search(self, target):
        current = self.head

        while current is not None:
            if current.data == target:
                return True
            current = current.next
        return False

    def delete(self, target):
        if self.head is None:
            return
        if self.head.data == target:
            self.head = self.head.next
            return
        current = self.head
        while current.next is not None:
            if current.next.data == target:
                current.next = current.next.next
                return
            current = current.next

    def display(self):
        current = self.head
        while current is not None:
            print(current.data, end=" -> ")
            current = current.next
        print("None")
        
        
        
ll = SinglyLinkedList()

ll.insert(10)
ll.insert(20)
ll.insert(30)
ll.display()
print(ll.search(20))
ll.delete(20)
ll.display()
