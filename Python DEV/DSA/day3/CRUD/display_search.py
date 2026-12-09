
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
    
    def insert_start(self,data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        
    def insert_end(self,data):
        newnode = Node(data)
        current = self.head
        if current is None:
           self.head = newnode
           return
        while current.next is not None:
          current = current.next
        current.next = newnode
        
    def delete_start(self):
        self.head = self.head.next
        
    def delete_end(self):
        current = self.head
        while current.next.next is not None:
            current = current.next
            current.next = None

    def display(self):
      current = self.head
      while current is not None:
        print(current.data,end="->")
        current = current.next
      if current == None:
        print(None)

    def search(self,target):
      current = self.head
      while current is not None:
         if current.data == target:
            print(True)
         current = current.next
      
        
        



node1 = Node(10)
node2 = Node(20)
node3 = Node(30)

node1.next = node2
node2.next = node3

ll = LinkedList()

ll.head = node1
ll.insert_end(40)
ll.display()
ll.search(100)



