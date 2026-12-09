class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.head = None

    def push(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node

    def pop(self):
        if self.head is None:
            return "Stack is empty"

        removed = self.head.data
        self.head = self.head.next
        return removed

    def peek(self):
        if self.head is None:
            return "Stack is empty"

        return self.head.data


s = Stack()

s.push(10)
s.push(20)
s.push(30)

print(s.peek())  # 30
print(s.pop())   # 30
print(s.peek())  # 20