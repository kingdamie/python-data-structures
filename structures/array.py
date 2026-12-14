# Array (a Python list)
# Getting an item by index: O(1)
# Searching for a value: O(n), or O(log n) if the list is sorted


# without binary search: check every item one by one
def linear_search(items, target):
    steps = 0
    for index in range(len(items)):
        steps += 1
        if items[index] == target:
            return index, steps
    return -1, steps


# with binary search: the list must be sorted, then we cut it in half each step
def binary_search(items, target):
    low = 0
    high = len(items) - 1
    steps = 0

    while low <= high:
        steps += 1
        middle = (low + high) // 2

        if items[middle] == target:
            return middle, steps
        elif items[middle] < target:
            low = middle + 1  # target is in the right half
        else:
            high = middle - 1  # target is in the left half

    return -1, steps


def demo():
    prices = [500, 1200, 1500, 2500, 3000, 4500, 6000, 8000]
    print("Prices:", prices)
    print("Price at index 3:", prices[3], "(O(1), no searching needed)")

    print("\n--- Without binary search ---")
    index, steps = linear_search(prices, 6000)
    print(f"Found 6000 at index {index} after {steps} steps")

    print("\n--- With binary search ---")
    index, steps = binary_search(prices, 6000)
    print(f"Found 6000 at index {index} after {steps} steps")

    print("\n--- Same search on 1,000,000 numbers ---")
    numbers = list(range(1_000_000))
    _, steps = linear_search(numbers, 999_999)
    print(f"Linear search: {steps} steps")
    _, steps = binary_search(numbers, 999_999)
    print(f"Binary search: {steps} steps")


if __name__ == "__main__":
    demo()
