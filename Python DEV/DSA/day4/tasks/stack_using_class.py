class Stack:
  def __init__(self):
    self.stack = []

  def push(self,value):
    self.stack.append(value)
    return self.stack
    
  def pop(self):
    self.stack.pop()
    return self.stack

  def peek(self):
    return self.stack[-1]

  def display(self):
    return self.stack



s = Stack()
s.push(10)
s.push(20)
s.pop()
s.peek()
s.display()