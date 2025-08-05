class QueueUsingList:
    def __init__(self):
        self.queue = []

    def enqueue(self, item):
        self.queue.append(item)  # Add item to the rear
        print(f"Enqueued: {item}")

    def dequeue(self):
        if not self.is_empty():
            item = self.queue.pop(0)  # Remove item from the front
            print(f"Dequeued: {item}")
            return item
        else:
            print("Queue is empty!")
            return None

    def peek(self):
        if not self.is_empty():
            return self.queue[0]
        else:
            print("Queue is empty!")
            return None

    def is_empty(self):
        return len(self.queue) == 0

    def size(self):
        return len(self.queue)

# Example usage
queue = QueueUsingList()
queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)
print("Front item:", queue.peek())
queue.dequeue()
print("Queue size:",queue.size())
