class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, value):
        self.queue.append(value)

    def dequeue(self):
        if not self.queue:
            return "Queue is empty"

        return self.queue.pop(0)

    def peek(self):
        if not self.queue:
            return "Queue is empty"

        return self.queue[0]

    def display(self):
        print(self.queue)


q = Queue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

q.display()        # [10, 20, 30]
print(q.peek())    # 10
print(q.dequeue()) # 10

q.display()        # [20, 30]