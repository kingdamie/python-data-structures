from structures.binary_tree import BinarySearchTree, naive_search
from structures.hashmap import HashMap, NaivePhoneBook
from structures.heap import MinHeap, NaiveTicketList


# heap
def test_heap_pops_smallest_first():
    heap = MinHeap()
    for number in [5, 1, 4, 2, 3]:
        heap.push(number)
    result = []
    while heap.size() > 0:
        result.append(heap.pop())
    assert result == [1, 2, 3, 4, 5]


def test_heap_peek_does_not_remove():
    heap = MinHeap()
    heap.push(7)
    heap.push(2)
    assert heap.peek() == 2
    assert heap.size() == 2


def test_empty_heap_returns_none():
    assert MinHeap().pop() is None


def test_naive_ticket_list_gets_most_urgent():
    tickets = NaiveTicketList()
    tickets.add((3, "low"))
    tickets.add((1, "urgent"))
    assert tickets.next() == (1, "urgent")


# hashmap
def test_hashmap_set_and_get():
    phone_book = HashMap()
    phone_book.set("Tunde", "0801")
    assert phone_book.get("Tunde") == "0801"
    assert phone_book.get("Nobody") is None


def test_hashmap_update_existing_key():
    phone_book = HashMap()
    phone_book.set("Tunde", "0801")
    phone_book.set("Tunde", "0809")
    assert phone_book.get("Tunde") == "0809"
    assert phone_book.keys() == ["Tunde"]


def test_hashmap_delete():
    phone_book = HashMap()
    phone_book.set("Tunde", "0801")
    assert phone_book.delete("Tunde") is True
    assert phone_book.delete("Tunde") is False
    assert phone_book.get("Tunde") is None


def test_hashmap_handles_many_keys():
    # more keys than buckets, so some buckets hold more than one pair
    numbers = HashMap(size=3)
    for i in range(20):
        numbers.set(i, i * 10)
    assert numbers.get(15) == 150
    assert len(numbers.keys()) == 20


def test_naive_phone_book():
    phone_book = NaivePhoneBook()
    phone_book.add("Amaka", "0802")
    assert phone_book.get("Amaka") == "0802"


# binary search tree
def test_tree_in_order_is_sorted():
    tree = BinarySearchTree()
    for score in [50, 30, 70, 20, 40]:
        tree.insert(score)
    assert tree.in_order() == [20, 30, 40, 50, 70]


def test_tree_ignores_duplicates():
    tree = BinarySearchTree()
    tree.insert(5)
    tree.insert(5)
    assert tree.size == 1


def test_tree_search():
    tree = BinarySearchTree()
    for score in [50, 30, 70]:
        tree.insert(score)
    assert tree.search(70) == (True, 2)
    assert tree.search(99)[0] is False


def test_sorted_input_makes_tree_a_line():
    tree = BinarySearchTree()
    for score in [10, 20, 30, 40, 50]:
        tree.insert(score)
    assert tree.height() == 5


def test_tree_beats_list_search():
    scores = [50, 30, 70, 20, 40, 60, 80, 35, 65]
    tree = BinarySearchTree()
    for score in scores:
        tree.insert(score)
    _, list_steps = naive_search(scores, 65)
    _, tree_steps = tree.search(65)
    assert tree_steps < list_steps
