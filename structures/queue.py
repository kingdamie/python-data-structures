# Queue: First In, First Out (FIFO), like a line at the bank
# enqueue, dequeue: O(1)


# without a proper queue: removing from the front of a Python list
class NaiveQueue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    # O(n): every other item moves one place forward
    def dequeue(self):
        if len(self.items) == 0:
            return None
        return self.items.pop(0)


# with a queue: keep a link to the front and the back
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.back = None
        self.size = 0

    # O(1): join at the back
    def enqueue(self, item):
        node = Node(item)
        if self.back is None:
            self.front = node
            self.back = node
        else:
            self.back.next = node
            self.back = node
        self.size += 1

    # O(1): leave from the front
    def dequeue(self):
        if self.front is None:
            return None
        item = self.front.value
        self.front = self.front.next
        if self.front is None:
            self.back = None
        self.size -= 1
        return item

    def peek(self):
        if self.front is None:
            return None
        return self.front.value

    def is_empty(self):
        return self.size == 0


def demo():
    print("--- Without queue ---")
    naive = NaiveQueue()
    naive.enqueue("Tunde")
    naive.enqueue("Amaka")
    print("Served:", naive.dequeue(), "(Amaka had to move forward)")

    print("\n--- With queue ---")
    bank = Queue()
    bank.enqueue("Tunde")
    bank.enqueue("Amaka")
    bank.enqueue("Musa")
    print("Next customer:", bank.peek())

    while not bank.is_empty():
        print("Served:", bank.dequeue())


if __name__ == "__main__":
    demo()
