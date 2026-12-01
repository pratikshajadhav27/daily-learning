class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val):
        self.stack.append(val)
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)

    def pop(self):
        if not self.stack:
            return "Stack is empty"
        removed = self.stack.pop()
        if removed == self.min_stack[-1]:
            self.min_stack.pop()
        return removed

    def get_min(self):
        if not self.min_stack:
            return "Stack is empty"
        return self.min_stack[-1]