class Stack:
    def __init__(self):
        self.stack = []

    def push(self, item):
        self.stack.append(item)

    def pop(self):
        if self.is_empty():
            return "Stack is empty!"
        return self.stack.pop()

    def peek(self):
        if self.is_empty():
            return "Stack is empty!"
        return self.stack[-1]

    def is_empty(self):
        return len(self.stack) == 0

    def size(self):
        return len(self.stack)
    # Example Usage
my_stack = Stack()
my_stack.push(10)
my_stack.push(20)
print("Top element:", my_stack.peek())  # Output: 20
print("Popped element:", my_stack.pop())  # Output: 20
print("Stack size:", my_stack.size())#Output: 1