from structures.array import binary_search, linear_search
from structures.linked_list import LinkedList
from structures.queue import NaiveQueue, Queue
from structures.stack import Stack, is_balanced


# array
def test_linear_search_finds_item():
    assert linear_search([5, 3, 9], 9) == (2, 3)


def test_binary_search_finds_item():
    index, steps = binary_search([1, 3, 5, 7, 9], 7)
    assert index == 3


def test_binary_search_missing_item():
    index, steps = binary_search([1, 3, 5], 4)
    assert index == -1


def test_binary_search_uses_fewer_steps():
    numbers = list(range(1_000))
    _, linear_steps = linear_search(numbers, 999)
    _, binary_steps = binary_search(numbers, 999)
    assert linear_steps == 1_000
    assert binary_steps <= 10


# linked list
def test_linked_list_add_first_and_last():
    songs = LinkedList()
    songs.add_last("B")
    songs.add_first("A")
    songs.add_last("C")
    assert songs.to_list() == ["A", "B", "C"]
    assert songs.size == 3


def test_linked_list_remove():
    songs = LinkedList()
    for song in ["A", "B", "C"]:
        songs.add_last(song)
    assert songs.remove("B") is True
    assert songs.remove("Z") is False
    assert songs.to_list() == ["A", "C"]


def test_linked_list_contains():
    songs = LinkedList()
    songs.add_first("A")
    assert songs.contains("A") is True
    assert songs.contains("B") is False


# stack
def test_stack_is_last_in_first_out():
    stack = Stack()
    stack.push(1)
    stack.push(2)
    stack.push(3)
    assert stack.pop() == 3
    assert stack.peek() == 2
    assert stack.size() == 2


def test_empty_stack_returns_none():
    assert Stack().pop() is None


def test_balanced_brackets():
    assert is_balanced("{[()]}") is True
    assert is_balanced("{[(])}") is False
    assert is_balanced("((") is False


# queue
def test_queue_is_first_in_first_out():
    queue = Queue()
    queue.enqueue("Tunde")
    queue.enqueue("Amaka")
    assert queue.dequeue() == "Tunde"
    assert queue.dequeue() == "Amaka"
    assert queue.dequeue() is None
    assert queue.is_empty() is True


def test_naive_queue_gives_same_order():
    queue = NaiveQueue()
    queue.enqueue("Tunde")
    queue.enqueue("Amaka")
    assert queue.dequeue() == "Tunde"
