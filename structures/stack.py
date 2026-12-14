# Stack: Last In, First Out (LIFO), like a pile of plates
# push, pop, peek: O(1)


class Stack:
    def __init__(self):
        self.items = []

    # O(1)
    def push(self, item):
        self.items.append(item)

    # O(1)
    def pop(self):
        if self.is_empty():
            return None
        return self.items.pop()

    # O(1): look at the top without removing it
    def peek(self):
        if self.is_empty():
            return None
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)


# a common use: check that brackets are opened and closed in the right order
def is_balanced(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = Stack()

    for char in text:
        if char in "([{":
            stack.push(char)
        elif char in ")]}":
            if stack.pop() != pairs[char]:
                return False

    return stack.is_empty()


def demo():
    print("--- Undo in a shopping cart ---")
    history = Stack()
    history.push("added rice")
    history.push("added beans")
    history.push("removed rice")
    print("Last action:", history.peek())

    print("Undo:", history.pop())
    print("Undo:", history.pop())
    print("Actions left:", history.size())

    print("\n--- Balanced brackets ---")
    for text in ["{[()]}", "{[(])}", "(("]:
        print(text, "->", is_balanced(text))


if __name__ == "__main__":
    demo()
