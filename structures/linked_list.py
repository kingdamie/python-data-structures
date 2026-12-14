# Linked list
# Each node holds a value and a link to the next node.
# Add to the front: O(1)
# Find, add to the end, remove: O(n)


# without a linked list: a Python list has to move every item to add at the front
def naive_add_first(items, value):
    items.insert(0, value)  # O(n): every item shifts one place to the right


# with a linked list: the new node just points to the old first node
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    # O(1)
    def add_first(self, value):
        node = Node(value)
        node.next = self.head
        self.head = node
        self.size += 1

    # O(n): we walk to the last node first
    def add_last(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = node
        self.size += 1

    # O(n)
    def contains(self, value):
        current = self.head
        while current is not None:
            if current.value == value:
                return True
            current = current.next
        return False

    # O(n)
    def remove(self, value):
        if self.head is None:
            return False

        if self.head.value == value:
            self.head = self.head.next
            self.size -= 1
            return True

        current = self.head
        while current.next is not None:
            if current.next.value == value:
                current.next = current.next.next  # skip over the removed node
                self.size -= 1
                return True
            current = current.next
        return False

    def to_list(self):
        items = []
        current = self.head
        while current is not None:
            items.append(current.value)
            current = current.next
        return items


def demo():
    print("--- Without linked list ---")
    songs = ["Song B", "Song C"]
    naive_add_first(songs, "Song A")
    print("Playlist:", songs, "(every song moved to make space)")

    print("\n--- With linked list ---")
    playlist = LinkedList()
    playlist.add_last("Song B")
    playlist.add_last("Song C")
    playlist.add_first("Song A")
    print("Playlist:", playlist.to_list())

    playlist.remove("Song B")
    print("After removing Song B:", playlist.to_list())
    print("Has Song C?", playlist.contains("Song C"))
    print("Size:", playlist.size)


if __name__ == "__main__":
    demo()
