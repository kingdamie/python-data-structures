import time

from django.http import JsonResponse
from django.urls import reverse

from structures.array import binary_search, linear_search
from structures.binary_tree import BinarySearchTree, naive_search
from structures.hashmap import HashMap
from structures.heap import MinHeap
from structures.linked_list import LinkedList
from structures.queue import Queue
from structures.stack import Stack, is_balanced


# read a number from the URL, e.g. ?find=6000
def get_number(request, name, default):
    try:
        return int(request.GET.get(name, default))
    except ValueError:
        return default


def index(request):
    names = ["array", "linked-list", "stack", "queue", "heap", "hashmap", "binary-tree", "big-o"]
    links = {}
    for name in names:
        links[name] = request.build_absolute_uri(reverse(f"api:{name}"))
    return JsonResponse(links)


# ex: /array/?find=6000
def array_view(request):
    prices = [500, 1200, 1500, 2500, 3000, 4500, 6000, 8000]
    target = get_number(request, "find", 6000)

    linear_index, linear_steps = linear_search(prices, target)
    binary_index, binary_steps = binary_search(prices, target)

    return JsonResponse({
        "prices": prices,
        "find": target,
        "linear_search": {"index": linear_index, "steps": linear_steps, "big_o": "O(n)"},
        "binary_search": {"index": binary_index, "steps": binary_steps, "big_o": "O(log n)"},
    })


# ex: /linked-list/?add=Song D
def linked_list_view(request):
    playlist = LinkedList()
    playlist.add_last("Song B")
    playlist.add_last("Song C")
    playlist.add_first("Song A")

    new_song = request.GET.get("add")
    if new_song:
        playlist.add_first(new_song)

    return JsonResponse({
        "playlist": playlist.to_list(),
        "size": playlist.size,
        "big_o": {"add_first": "O(1)", "add_last": "O(n)", "contains": "O(n)"},
    })


# ex: /stack/?undo=2&brackets={[()]}
def stack_view(request):
    history = Stack()
    history.push("added rice")
    history.push("added beans")
    history.push("removed rice")

    undo_count = get_number(request, "undo", 1)
    undone = []
    for i in range(undo_count):
        action = history.pop()
        if action is None:
            break
        undone.append(action)

    brackets = request.GET.get("brackets", "{[()]}")

    return JsonResponse({
        "undone": undone,
        "actions_left": history.items,
        "brackets": brackets,
        "brackets_balanced": is_balanced(brackets),
        "big_o": {"push": "O(1)", "pop": "O(1)"},
    })


# ex: /queue/?join=Bola
def queue_view(request):
    bank = Queue()
    bank.enqueue("Tunde")
    bank.enqueue("Amaka")
    bank.enqueue("Musa")

    new_customer = request.GET.get("join")
    if new_customer:
        bank.enqueue(new_customer)

    served = []
    while not bank.is_empty():
        served.append(bank.dequeue())

    return JsonResponse({
        "served_in_order": served,
        "big_o": {"enqueue": "O(1)", "dequeue": "O(1)"},
    })


# ex: /heap/
def heap_view(request):
    support = MinHeap()
    support.push((3, "Change profile picture"))
    support.push((1, "Payment failed"))
    support.push((2, "Can't log in"))
    support.push((1, "Money deducted twice"))

    handled = []
    while support.size() > 0:
        priority, title = support.pop()
        handled.append({"priority": priority, "title": title})

    return JsonResponse({
        "handled_in_order": handled,
        "big_o": {"push": "O(log n)", "pop": "O(log n)", "peek": "O(1)"},
    })


# ex: /hashmap/?name=Amaka
def hashmap_view(request):
    phone_book = HashMap()
    phone_book.set("Tunde", "0801 000 0001")
    phone_book.set("Amaka", "0802 000 0002")
    phone_book.set("Musa", "0803 000 0003")

    name = request.GET.get("name", "Amaka")

    return JsonResponse({
        "name": name,
        "phone": phone_book.get(name),
        "contacts": phone_book.keys(),
        "big_o": {"set": "O(1)", "get": "O(1)", "delete": "O(1)"},
    })


# ex: /binary-tree/?find=65
def binary_tree_view(request):
    scores = [50, 30, 70, 20, 40, 60, 80, 35, 65]
    target = get_number(request, "find", 65)

    tree = BinarySearchTree()
    for score in scores:
        tree.insert(score)

    list_found, list_steps = naive_search(scores, target)
    tree_found, tree_steps = tree.search(target)

    return JsonResponse({
        "scores": scores,
        "sorted": tree.in_order(),
        "height": tree.height(),
        "find": target,
        "list_search": {"found": list_found, "steps": list_steps, "big_o": "O(n)"},
        "tree_search": {"found": tree_found, "steps": tree_steps, "big_o": "O(log n)"},
    })


# ex: /big-o/?n=100000
# the same search done 3 ways, so you can see how the time grows with n
def big_o_view(request):
    n = get_number(request, "n", 100000)
    if n < 1:
        n = 1
    if n > 1_000_000:
        n = 1_000_000

    numbers = list(range(n))
    numbers_set = set(numbers)  # a set is a hashmap with keys only
    target = n - 1  # the last number: the worst case for linear search

    start = time.perf_counter()
    _, linear_steps = linear_search(numbers, target)
    linear_ms = (time.perf_counter() - start) * 1000

    start = time.perf_counter()
    _, binary_steps = binary_search(numbers, target)
    binary_ms = (time.perf_counter() - start) * 1000

    start = time.perf_counter()
    target in numbers_set
    hash_ms = (time.perf_counter() - start) * 1000

    return JsonResponse({
        "n": n,
        "linear_search": {"big_o": "O(n)", "steps": linear_steps, "ms": round(linear_ms, 4)},
        "binary_search": {"big_o": "O(log n)", "steps": binary_steps, "ms": round(binary_ms, 4)},
        "hash_lookup": {"big_o": "O(1)", "steps": 1, "ms": round(hash_ms, 4)},
    })
