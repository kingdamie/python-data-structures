# Data Structures in Python and Django

This is practice work on data structures and Big-O notation. It covers arrays, linked lists, stacks, queues, heaps, hashmaps and binary search trees.

Each file in `structures/` shows the problem solved **without** the data structure, then **with** it. Each file also has a runnable `demo()`.
The Django app in `api/` puts every data structure behind a URL so you can try it in the browser.

| # | Data structure | Example | Big-O | File |
|---|---|---|---|---|
| 1 | Array | Search product prices: linear vs binary search | get `O(1)`, search `O(n)` / `O(log n)` | [`array.py`](structures/array.py) |
| 2 | Linked list | Music playlist | add first `O(1)`, find `O(n)` | [`linked_list.py`](structures/linked_list.py) |
| 3 | Stack | Undo in a shopping cart, balanced brackets | push/pop `O(1)` | [`stack.py`](structures/stack.py) |
| 4 | Queue | Customers at a bank | enqueue/dequeue `O(1)` | [`queue.py`](structures/queue.py) |
| 5 | Heap | Support tickets, most urgent first | push/pop `O(log n)`, peek `O(1)` | [`heap.py`](structures/heap.py) |
| 6 | Hashmap | Phone book lookup by name | set/get `O(1)` | [`hashmap.py`](structures/hashmap.py) |
| 7 | Binary search tree | Student scores, search and sort | search `O(log n)`, `O(n)` if unbalanced | [`binary_tree.py`](structures/binary_tree.py) |

## Setup

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Run the demos (no Django)

```bash
python main.py              # run every demo
python main.py heap         # run one data structure
python -m structures.stack  # or run a file directly
```

## Run the Django app

```bash
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ to see every endpoint.

| Endpoint | Try it |
|---|---|
| `/array/` | `/array/?find=6000` |
| `/linked-list/` | `/linked-list/?add=Song D` |
| `/stack/` | `/stack/?undo=2&brackets={[(])}` |
| `/queue/` | `/queue/?join=Bola` |
| `/heap/` | `/heap/` |
| `/hashmap/` | `/hashmap/?name=Musa` |
| `/binary-tree/` | `/binary-tree/?find=80` |
| `/big-o/` | `/big-o/?n=1000000` |

`/big-o/` runs the same search three ways (linear, binary, hash lookup) and shows the steps and time for each. Change `n` from `1000` to `1000000` to see linear search slow down while the other two stay almost the same.

Example response from `/big-o/?n=1000000`:

```json
{
  "n": 1000000,
  "linear_search": {"big_o": "O(n)", "steps": 1000000, "ms": 29.27},
  "binary_search": {"big_o": "O(log n)", "steps": 20, "ms": 0.008},
  "hash_lookup": {"big_o": "O(1)", "steps": 1, "ms": 0.0016}
}
```

## Test

```bash
pytest -v                    # data structures
python manage.py test api    # Django endpoints
```

## Key takeaways

- **Array**: reading by index is instant. Searching is slow unless the list is sorted, then binary search halves the work each step.
- **Linked list**: adding to the front is instant because nothing moves. Finding something means walking node by node.
- **Stack**: last in, first out. Good for undo, the back button and checking brackets.
- **Queue**: first in, first out. Good for orders, jobs and anything that must be served in turn.
- **Heap**: always gives you the smallest (or most urgent) item quickly. Good for priority queues.
- **Hashmap**: jumps straight to a value using its key. That's why Python's `dict` is so fast.
- **Binary search tree**: keeps data sorted and searches fast, but only if it stays balanced. Inserting sorted data turns it into a line.

Big-O does not measure seconds. It measures how the work grows as the data grows.

## Notes

- The data lives in memory and is rebuilt on every request, so nothing is saved between requests.
- In a real app, the queue would be Celery or Redis, the cache would be Redis, and the database index would do the tree's job.
