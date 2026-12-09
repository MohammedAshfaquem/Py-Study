class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, value):
        new_node = Node(value)

        if self.rear is None:
            self.front = self.rear = new_node
            return

        self.rear.next = new_node
        self.rear = new_node

    def dequeue(self):
        if self.front is None:
            return "Queue is empty"

        removed = self.front.data
        self.front = self.front.next

        if self.front is None:
            self.rear = None

        return removed

    def peek(self):
        if self.front is None:
            return "Queue is empty"

        return self.front.data


q = Queue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

print(q.peek())      # 10
print(q.dequeue())   # 10
print(q.peek())      # 20
print(q.dequeue())   # 20
print(q.dequeue())   # 30
print(q.dequeue())   # Queue is empty