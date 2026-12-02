import heapq

class MinHeap:
    def __init__(self):
        self.heap = []

    def push(self, val):
        heapq.heappush(self.heap, val)

    def pop_min(self):
        if not self.heap:
            return "Heap is empty"
        return heapq.heappop(self.heap)

    def peek_min(self):
        if not self.heap:
            return "Heap is empty"
        return self.heap[0]