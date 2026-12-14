# Heap (min-heap): the smallest item is always at the top
# peek: O(1)
# push, pop: O(log n)
#
# It is stored in a normal list. For the item at index i:
#   parent      = (i - 1) // 2
#   left child  = 2 * i + 1
#   right child = 2 * i + 2


# without a heap: search the whole list every time for the most urgent ticket
class NaiveTicketList:
    def __init__(self):
        self.tickets = []

    def add(self, ticket):
        self.tickets.append(ticket)

    # O(n): look at every ticket
    def next(self):
        if len(self.tickets) == 0:
            return None
        smallest = self.tickets[0]
        for ticket in self.tickets:
            if ticket < smallest:
                smallest = ticket
        self.tickets.remove(smallest)
        return smallest


# with a heap
class MinHeap:
    def __init__(self):
        self.items = []

    # O(log n): add at the end, then move it up while it is smaller than its parent
    def push(self, item):
        self.items.append(item)
        index = len(self.items) - 1

        while index > 0:
            parent = (index - 1) // 2
            if self.items[index] < self.items[parent]:
                self.items[index], self.items[parent] = self.items[parent], self.items[index]
                index = parent
            else:
                break

    # O(log n): take the top, put the last item there, then move it down
    def pop(self):
        if len(self.items) == 0:
            return None

        smallest = self.items[0]
        last = self.items.pop()

        if len(self.items) > 0:
            self.items[0] = last
            index = 0

            while True:
                left = 2 * index + 1
                right = 2 * index + 2
                smaller = index

                if left < len(self.items) and self.items[left] < self.items[smaller]:
                    smaller = left
                if right < len(self.items) and self.items[right] < self.items[smaller]:
                    smaller = right

                if smaller == index:
                    break

                self.items[index], self.items[smaller] = self.items[smaller], self.items[index]
                index = smaller

        return smallest

    # O(1)
    def peek(self):
        if len(self.items) == 0:
            return None
        return self.items[0]

    def size(self):
        return len(self.items)


def demo():
    # (priority, title): 1 is the most urgent
    tickets = [
        (3, "Change profile picture"),
        (1, "Payment failed"),
        (2, "Can't log in"),
        (1, "Money deducted twice"),
    ]

    print("--- Without heap ---")
    naive = NaiveTicketList()
    for ticket in tickets:
        naive.add(ticket)
    print("Most urgent:", naive.next(), "(checked every ticket)")

    print("\n--- With heap ---")
    support = MinHeap()
    for ticket in tickets:
        support.push(ticket)

    print("Most urgent:", support.peek())
    while support.size() > 0:
        priority, title = support.pop()
        print(f"Handling priority {priority}: {title}")


if __name__ == "__main__":
    demo()
